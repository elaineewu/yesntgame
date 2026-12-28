# Yesn't

A daily word game. One shopkeeper has a secret rule about words. Offer any word, get a yes or a no, and crack the rule.

No build step: host the folder on any static host. Add rules to the `TALES` list in `index.html`. Sundays use the `SUN` list instead: two shopkeepers, two rules (preview one at `/?sunday`). `words.txt` is the dictionary (see `words-LICENSE.txt`).

Visits are counted with Vercel Web Analytics. Open the site with `?me` to leave a browser out.

`api/count.js` keeps anonymous daily totals (opened, started, finished, cracked) in an Upstash Redis database connected in Vercel. See them at `/stats.html`. Without a database the game works the same and nothing is counted.
