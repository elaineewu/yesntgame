# Picking up Yesn't in a new chat

This file and `promo/` are kept out of the website by `.vercelignore`. `README.md` covers the game itself.

## Where things are
- Yesn't: https://yesnt.org, this repo. Pushing to `main` puts it live in about 40 seconds. Stats: https://yesnt.org/stats.html
- The old address yesntgame.vercel.app must stay connected and not be redirected in Vercel: the page itself moves a player's streak over.
- Tiny Town: https://playtinytown.vercel.app, repo `elaineewu/tiny-town`. A separate game with a home-screen link to Yesn't.
- `?me` leaves a browser out of the counts, `?notme` counts it again, `?sunday` previews a Sunday round. `?practice` replays today as often as you like (refresh to start over), `?practice=2` a past day; neither is counted or saved.
- #1 was Dec 27 2026. New puzzle at each player's own midnight. The nine-week weekday rotation repeats from #65 (Mar 1 2027), so fresh rules are wanted before then.
- A monthly scheduled task (1st, 5:43 PM ET) reports the stats.

## Choices already made
- Never offer: "never uses the same letter twice", "exactly one vowel", "has a J, Q, X or Z", or one specific letter ("has a T"). Too easy or arbitrary.
- Sundays pair two shopkeepers. Only one of the two rules may be easy.
- No "town against shopkeeper" score: built, then removed.
- Asked for options? Give options first and change nothing.
- The yellow "n't" sticker (`nt` in `index.html`) is only for the final quiz and the losing screen. Elaine took it off the refused box because it ran into the red words. In the final quiz all five words show at once and the player taps to stick n't on the ones the shopkeeper would refuse (`quiz`). A loss says "crackedn't". The date shows under the day number. Elaine chose this on Dec 30 over full redesigns: keep the pixel town and the goat.
- `promo/howto.py` still clicks the old one-word quiz, so check its last slides before the next how-to post.
- After the fifth answer a full-screen result (`reveal` in `index.html`) says won, lost or one more try, before the newspaper page.
- Archive plays change neither streaks nor stats. The crack percentage shows one decimal, once five people have finished. The Archive shows it too, as a plain line under the date ("87.5% of people cracked it"). Difficulty labels, colors and tags were tried there and turned down.
- Goat icon: whole body, yellow background, not just the head.

## TikTok (@yesnt.org), from Dec 28 2026
Three posts a day about the PREVIOUS day's rule, never today's, and never giving the rule away. Sound: the Wii U Mini song. Five hashtags at most: #dailygame #wordgame #krillion #brainteaser #yesnt
1. Funny answers slides: `promo/slides.py posts/<name>.json` (keeper numbers: 0 Mabel, 1 Otis, 2 Pru, 3 Walt, 5 Fitz, 7 Bram). The words are ones we choose, not real players' answers, so don't call them that. Check each yes and no against the real rule.
2. How to play slides with real game screens: `promo/howto.py`
3. One-image meme with a real game line: `promo/meme.py`
Voice: dry, lowercase captions, very few words, like Krillion's @youareoneinakrillion, in Yesn't's own look.

Mabel (#2): all three made. Funny answers posted Dec 28. How to play and meme are for Dec 29.
Fitz (#3): all three made, to post Dec 30, not before. Words used: fish, sorry, opinion, pants, underpants, nemesis, toilet, mermaid, crab, grandma, taxes, divorced, salmon, tuna, mom.
Next: Pru (#4, Dec 30's rule), to post Dec 31.
`promo/check.py` tests words against a day's real rule. Turn off joined letters in the pixel font (already done in the scripts), or "fish" reads as "Ash".

## Running the promo scripts
They were written with fixed paths: this repo at `/home/claude/yesntgame`, output in `/home/claude/promo/daily`, `promo/server.js` copied to `/tmp/srv2.js`, and the fonts unpacked in `/tmp/fo`:
`mkdir -p /tmp/fo && cd /tmp/fo && for f in figtree pixelify-sans; do npm pack @fontsource-variable/$f@6.0.0 --silent | xargs -I{} sh -c 'mkdir -p $(basename {} .tgz) && tar xzf {} -C $(basename {} .tgz)'; done`
Needs Python Playwright. `howto.py` and `meme.py` are set to Fitz's day: change the date and the words for another shopkeeper. `promo/tests/` holds the checks used on the game.

## Ideas offered, not agreed
A sample puzzle on the home screen (most people who open the game don't start), a link from results to Tiny Town, an "add to home screen" tip, a clean word list for classrooms.
