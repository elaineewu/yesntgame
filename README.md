# Yesn't

Live at https://yesnt.org. A daily word game. One shopkeeper has a secret rule about words. Offer any word, get a yes or a no, and crack the rule.

No build step: host the folder on any static host. The `TALES` list in `index.html` holds 54 rules, Monday to Saturday for nine weeks, each week going from gentle to hard; `SHOPS` says who hosts. Sundays use the `SUN` list instead: two shopkeepers, two rules (preview one at `/?sunday`). `words.txt` is the dictionary, where a trailing dot marks a rare word (see `words-LICENSE.txt`).

The Archive button lists every rule before today's, by the player's own calendar. Archive plays are kept in the browser (`yesntpast`) and change neither the streak nor the daily totals.

Visits are counted with Vercel Web Analytics. Open the site with `?me` to leave a browser out.

`api/count.js` keeps anonymous daily totals (opened, started, finished, cracked, came back, shared, and roughly how many words people had offered) in an Upstash Redis database connected in Vercel. See them at `/stats.html`, which also names each day's rule once that day is over in every time zone. Finished players see the percentage who cracked that day (`/api/count?n=3`) once at least five have finished. The Archive shows the same percentage on each past day (`/api/count?past=1`). Without a database the game works the same and nothing is counted.
