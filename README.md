# SuperTrack list builder

This branch builds the "Best of all time" lists in the app's `best.js`. It is kept apart from `main` so none of it is served with the app.

- `BEST`: the main lists (500 per category). These are curated, so a refresh leaves them alone.
- `BEST_MORE`: the "spares", 150 per category. These are the next-best titles after the main 500. When a title on a main list is already on one of your lists, the app hides it and shows a spare in its place. **A periodic refresh only rebuilds the spares.**

Nothing here touches anyone's log. The app's entries live only on the phone.

## Layout

- `scripts/`: scoring scripts (Python 3, standard library only) plus two Node scripts that write `best.js`.
  - `films_res.py`, `tv_res.py`, `g_res.py`, `b_res.py`, `m_res.py`: score every candidate and write the top 750–800 of each category to `data/*_res.json`.
  - `reswrite.js`: run it in the app checkout. It reads `best.js` and the `data/*_res.json` files, picks the first 150 candidates per category that aren't on the main list, and rewrites `BEST_MORE` at the end of `best.js`. Cleanup goes in its `DROP` (titles to leave out), `TF` (title fixes) and `AU` (creators to fill in) tables.
  - `films_v2.py`, `tv500.py`, `g500b.py`, `b500c.py`, `m500.py`: the scripts that built the main lists. Use them for reference only.
  - `wdbook.py`, `wdgame.py`, `wdtv.py`, `detail.py`, `gdetail.py`, `tvdetail*.py`, `mlinks.py`, `tvcreators.py`, `intro2.py`: fetchers for Wikidata, Metacritic and MyAnimeList.
- `fetchers/`: the exact one-off commands that produced the other `data/*.json` files, recovered from the session that built the lists. Each file is named after the JSON file it writes.
- `data/`: cached source data (scores, candidates, Wikidata facts). Scripts read it from `$LB_DATA`, which defaults to `data/`.
- `tests/`: Playwright checks for the app.

## Rules the lists follow

Keep these when you refresh.

**Movies**
- Released 1940 on.
- Score: Metacritic critic score and user score, each counted less when few people reviewed it, plus how widely known the film is (Wikipedia languages, number of user ratings).
- Animated films and anime count. Documentaries and concert films don't.

**TV**
- First aired 1990 on. Exceptions on the main list, at the owner's request: Seinfeld and The Simpsons (1989).
- Genres: drama, comedy, sci-fi/fantasy, crime/thriller, horror and animation only.
- Never include reality, documentary, soap opera, talk, game or news shows, anthologies, TV films or specials.
- Sketch comedies stay; the owner asked for that.
- Anime that Metacritic doesn't cover is scored from MyAnimeList.

**Games**
- Released 1990 on.
- No re-releases or remasters. A real remake is listed as "Title (remake)".

**Books**
- Published 1927 on.
- Genres: fantasy, sci-fi, mystery, thriller, suspense and horror.
- Novels and novellas only, no short story collections.
- At most 10 books per author.

**Manga**
- Japanese manga, Korean manhwa and Chinese manhua series (MyAnimeList types Manga, Manhwa, Manhua). No light novels, novels, one-shots or doujinshi. For Korean and Chinese series Wikidata often has no author: take it from the MyAnimeList page (`fetchers/manhwa.sh.txt`).
- No erotica and no spin-offs of a series already listed.
- A few older classics are kept in on purpose (the `MUST` set in `m500.py`).

**Every row**
- Needs a creator: director, creator, developer, author, or writer and artist.

## Periodic refresh (spares only)

1. **Check out both branches.** Put `main` (the app) in one folder and this branch in another.
   ```
   git fetch origin list-builder main
   git worktree add ../lb origin/list-builder
   ```
2. **Fetch what's new since the last refresh.** Old titles' scores barely move, so refresh only recent data and merge it into the cached files. Keep the old entries.
   - **Movies, TV, games:** Metacritic browse pages sorted by score for the last two release years, then detail pages for titles not in `data/` (see `fetchers/mcfilms.sh.txt`, `fetchers/mctv.sh.txt`, `fetchers/games.sh.txt`, `scripts/detail.py`, `scripts/tvdetail.py`, `scripts/gdetail.py`).
   - **Wikidata facts for new candidates:** `scripts/wdtv.py`, `scripts/wdgame.py`, and `fetchers/wd.sh.txt` for films.
   - **Books:** `scripts/wdbook.py`, then `fetchers/bfame.sh.txt` and `fetchers/bookform.sh.txt` for new items.
   - **Manga:** the MyAnimeList ranking (`fetchers/malrank.sh.txt`), then `fetchers/wdmanga.sh.txt` and `scripts/mlinks.py` for new entries.
   - **How to send requests:** use the User-Agent `SuperTrackListBuilder/1.0 (personal, low-volume)`. Wait 2–3 seconds between requests. Wikipedia's API often refuses with "too many requests", so don't depend on it.
   - **Shortcut scripts** (they pace requests and use the right User-Agent, and only fetch detail pages for titles that could reach the spares):
     ```
     cp -r data ../olddata; export LB_WORK=/tmp/lbwork/
     python3 -I scripts/refresh_mc.py browse YEAR1 YEAR2 && python3 -I scripts/refresh_mc.py detail
     python3 -I scripts/refresh_merge.py mc
     python3 -I scripts/refresh_mal.py 2500 500 && python3 -I scripts/refresh_merge.py manga ../olddata/malrank.json
     python3 -I scripts/wdbook.py && python3 -I scripts/refresh_merge.py books ../olddata/wdbook.json
     ```
   - If a source fails, keep its cached data, carry on, and say so in the summary.
3. **Score.** From this folder, run each of these:
   ```
   python3 -I scripts/films_res.py
   python3 -I scripts/tv_res.py
   python3 -I scripts/g_res.py
   python3 -I scripts/b_res.py
   python3 -I scripts/m_res.py
   ```
4. **Rewrite the spares.** In the app checkout, run `LB_DATA=<this folder>/data/ node <this folder>/scripts/reswrite.js`.
5. **Review the new spares.** Compare old and new `BEST_MORE`. `node scripts/compare.js OLD_best.js NEW_best.js` lists the changes and confirms the main lists are untouched. For every title that's new, check it against the rules above. Look in particular for TV films, specials, anthologies, documentaries, short films, spin-offs, erotica, and rows with no creator.
   - Fix problems by adding to `DROP`, `TF` or `AU` in `reswrite.js` and rerunning step 4.
   - Never change `BEST` (the main lists) or `BEST_FROM` in a refresh.
6. **Release.** In the app:
   - Bump `const VERSION="N"` in `app.js` and `media-log-vN` in `sw.js` by one.
   - Serve the checkout with `python3 -m http.server 8765`.
   - Run `node <this folder>/tests/tbest.js /tmp` and `node <this folder>/tests/t131.js /tmp`. Both must end with `errors []`.
   - Commit to `main` and push.
7. **Save the builder.** Commit the updated `data/` and any script changes to `list-builder` and push.
8. **Report.** Write a short summary: how many spares changed per category, the notable new titles, anything dropped and why, and any source that failed.

## Story orders (tl.js)

`tl.js` in the app holds the built-in story ("timeline") orders: `TL` maps a Wikidata franchise id to its name, a one-line note on what the order follows, the latest release year it covers (`y`), and its titles in story order as `[kind, title, year, Wikidata id]`. `WD_KIND` maps Wikidata classes to the five kinds so the app rarely needs to ask. The app shows everything Wikidata links to the franchise; titles in the story order are placed there, a newer title goes next to the one Wikidata says it follows or leads into, else at the end, and older titles the order leaves out are listed after it.

- **Source of truth:** `scripts/timelines/timelines.py` (hand-written: the order and years). Only well-established placements go in; a title whose place is disputed is left out rather than guessed.
- **Rebuild:** `python3 -I scripts/timelines/tl_build.py` resolves every title to its Wikidata item and picks each franchise (`data/tl2.json`, `data/classmap.json`; `resume NAME...` redoes only the named ones). Review any franchise whose Wikidata name differs from ours and fix `F` in `data/tl2.json`. Then `python3 -I scripts/timelines/tl_write.py YYYY-MM APP_CHECKOUT` writes `tl.js`.
- **Refresh step (quarterly):** for each franchise, list what Wikidata now links to it that was released after its `y`; add each new title to `timelines.py` at its place in the story when that place is clear from the release's own description, then rebuild. Never remove titles, and never change `WD_KIND`.
- **Tests:** `tests/tfrm.js` (canned Wikidata answers) must end with `errors []`; `tests/tfr.js` tries the live services.

## Publish guard

`scripts/guard.sh APP_CHECKOUT` must pass before anything is pushed to `main`. It refuses unless the new commit changes only the `BEST_MORE` line of `best.js`, the `TL` and `TL_AT` lines of `tl.js`, the `VERSION` line of `app.js` and the cache name in `sw.js`; every spare row is plain text with a 4-digit year and a whole-number rank; and every story-order row is a known kind, plain-text title, year and Wikidata id, with no franchise or title removed and the class data unchanged. The scheduled refresh runs the copy from `origin/list-builder` as fetched, never an edited one, and never changes `scripts/guard.sh` or `tests/`.
