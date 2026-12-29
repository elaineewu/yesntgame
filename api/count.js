// Anonymous daily totals, kept in Upstash Redis. Without a database connected it quietly does nothing.
const EPOCH = Date.UTC(2026, 11, 27);
const base = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
const token = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;

async function redis(cmds) {
  const r = await fetch(base + "/pipeline", { method: "POST", headers: { Authorization: "Bearer " + token }, body: JSON.stringify(cmds) });
  if (!r.ok) throw new Error("database " + r.status);
  const out = await r.json();
  const bad = out.find(x => x.error);
  if (bad) throw new Error(bad.error);
  return out.map(x => x.result);
}
// The percentage who cracked a day, or null until five people have finished.
const share = (won, lost) => +won + +lost >= 5 ? Math.round(+won / (+won + +lost) * 1000) / 10 : null;
const int = (v, lo, hi) => Number.isInteger(v) && v >= lo && v <= hi;

module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  const now = Math.floor((Date.now() - EPOCH) / 864e5) + 1;
  try {
    if (req.method === "GET") {
      if (!base || !token) return res.status(200).json({ ready: false, days: [] });
      // ?n=3 gives players just the share who cracked that day, once enough have finished for it to mean something.
      const q = new URL(req.url, "http://x").searchParams.get("n");
      if (q !== null) {
        const n = +q;
        if (!int(n, 1, now + 1)) return res.status(400).end();
        const [[won, lost]] = await redis([["HMGET", "yesnt:" + n, "won", "lost"]]);
        res.setHeader("Cache-Control", "public, max-age=0, s-maxage=30");
        return res.status(200).json({ pct: share(won, lost) });
      }
      // ?past=1 gives the Archive that same share for every day so far, as { "1": 62.5, ... }.
      if (new URL(req.url, "http://x").searchParams.has("past")) {
        const all = Array.from({ length: Math.max(1, now + 1) }, (_, i) => i + 1);
        const rows = await redis(all.map(n => ["HMGET", "yesnt:" + n, "won", "lost"]));
        const pct = {};
        rows.forEach(([w, l], i) => { const p = share(w, l); if (p !== null) pct[all[i]] = p; });
        res.setHeader("Cache-Control", "public, max-age=0, s-maxage=60");
        return res.status(200).json({ pct });
      }
      const ns = [];
      for (let n = now + 1; n > 0 && ns.length < 60; n--) ns.push(n);
      const rows = await redis(ns.map(n => ["HGETALL", "yesnt:" + n]));
      const days = rows.map((r, i) => {
        const d = { n: ns[i] };
        for (let j = 0; j < (r || []).length; j += 2) d[r[j]] = +r[j + 1];
        return d;
      }).filter(d => Object.keys(d).length > 1);
      return res.status(200).json({ ready: true, days });
    }
    if (req.method !== "POST") return res.status(405).end();
    const origin = req.headers.origin;
    if (origin && new URL(origin).host !== req.headers.host) return res.status(403).end();
    let b = req.body;
    if (typeof b === "string") b = JSON.parse(b);
    // Players can be a day ahead of or behind UTC.
    if (!b || !int(b.n, Math.max(1, now - 1), now + 1)) return res.status(400).end();
    const f = [];
    if (b.open === 1) f.push(["open", 1]);
    // "seen" is how many opens said whether they'd played before, so percentages only use those.
    if (b.open === 1 && int(b.back, 0, 1)) { f.push(["seen", 1]); if (b.back) f.push(["back", 1]); }
    if (b.start === 1) f.push(["start", 1]);
    // Where people quit: s0..s10 is how many got at least that far, e0..e10 how many finished from there.
    if (b.full === 1) {
      if (b.start === 1) f.push(["s0", 1]);
      if ([1, 3, 6, 10].includes(b.step)) f.push(["s" + b.step, 1]);
      if (b.shared === 1) f.push(["shared", 1]);
    }
    if (b.end === "won" || b.end === "lost") {
      if (!int(b.words, 0, 10) || !int(b.hints, 0, 3) || !int(b.tries, 1, 2)) return res.status(400).end();
      f.push([b.end, 1]);
      if (b.full === 1) f.push(["e" + [10, 6, 3, 1, 0].find(k => b.words >= k), 1]);
      if (b.end === "won") {
        f.push(["words", b.words], ["hints", b.hints]);
        if (b.tries === 1) f.push(["first", 1]);
      }
    }
    if (!f.length) return res.status(400).end();
    if (base && token) await redis(f.map(([k, v]) => ["HINCRBY", "yesnt:" + b.n, k, v]));
    return res.status(204).end();
  } catch (e) {
    console.error(e);
    return res.status(500).end();
  }
};
