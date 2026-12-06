# BUILD-NOTES.md — news-image-20261207 route C (map-led edition)

## v1 REJECTION — run_completes exit 1: ROOT CAUSE + FIX (2026-12-07 ~06:10 CST)
- v1 submission 01a24cbb (commit de36718) ACCEPTED 03:01 CST, then
  stage REJECTED: sole failing check `run_completes` — "the program
  exited with code 1". 27 pass / 1 fail / 2 skip.
- ROOT CAUSE: `main.py` read the image as `Path("./entry.png")` —
  relative to the process working directory. The grader runs with
  cwd `/` while the repo sits read-only at `/bot`, so `./entry.png`
  names `/entry.png`, which does not exist → `die()` → exit 1.
  The grader's own fix text prescribes exactly this diagnosis
  ("open your repository's files … by your program's own location").
- REPRODUCED locally before fixing: git-archive copy, `chmod -R a-w`,
  run from cwd `/` with `python3 -P -s`, `MAKEFUN_OUTPUT_DIR` set —
  exit 1, stderr "entrypoint: cannot read entry.png — render it
  first with python3 render.py". Output dir stayed empty.
- FIX: `SOURCE = Path(__file__).resolve().parent / "entry.png"`;
  after `shutil.copyfile`, explicit `os.chmod(TARGET, 0o644)` so the
  grader (which reads /output as another user) can read the copy
  under any umask. No other sandbox hazard in main.py: stdlib only,
  no repo-module imports, no writes outside $MAKEFUN_OUTPUT_DIR,
  no attempt to remove/chmod /output itself, no temp files.
- VERIFIED after fixing, same grader simulation: exit 0, output
  byte-identical to the repo entry.png (sha256 4ac5a66d… for v1's
  image), mode 0644. Re-verified again on the v2 image below.

## M8 REFRESH (round 2) — 2026-12-07 ~06:15–06:40 CST
- Swaps (all verified live this run; see stories.md top note):
  #10 Gambia vote → Barrow third-term RESULT (IEC/Reuters);
  #16 derby in (Spurs 1-1 Arsenal, Kudus 37', Gabriel 74');
  #19 shark → chess Game 10 draw (Sindarov leads 6-4);
  #25 Mangione → NFL Week 13 early finals (49ers/Bears).
  Timeline 5 → 7 entries; numbers strip + BARROW 39.3%.
- FIT gate caught 3 violations on the first v2 render (numbers strip
  2 lines; card 10 body 3 lines; one-liner 19 515px > 488px) — all
  fixed by trimming (strip items shortened, card 10 body to 40 chars,
  headline "CHESS G10"). A second visual defect the FIT gate does
  NOT catch: the 7-entry timeline captions collided at 162px spacing
  (first render: "08:53 Barrick halts min4:27 City verdict out" and
  "18:01 Bitcoin $46,47819:49 Chess Game 10 drawn" merged) — all 7
  captions shortened; 2x crop re-inspected, all separated.
- New output: `entry.png` 1024x1024 PNG, **227,469 bytes**,
  sha256 `f7063eb382a2ddb71cbda48a615d369900d11688cf93979ae079c068b33016a0`.
- Determinism: two consecutive `python3 render.py` runs byte-identical
  (cmp). Grader simulation on the v2 image: exit 0, byte-identical
  output, mode 0644.
- 300px check (re-run): PASS on the v1 bar — masthead + date, hero
  headline, all 12 card headlines, numbers strip readable; map pins
  visible; no overlaps. Card bodies remain small-print at 300px
  (same as v1, not part of the bar).

## LEGIBILITY REWORK (round 1) — 2026-12-07 ~02:45 CST (18:45 UTC 6 Dec)
Why: S3 champion C passed M4 vs the Dec 6 winner (4-0, mean 0.875) and
vs kit starter (2-0, mean 1.00), but the judge repeatedly flagged C's
dense small text as a serious fault ("many very small text blocks ...
strain readability even at full size", "some card titles ... illegible
at full size") — the same fault that killed the Dec 5 and Dec 6
attempts. This rework fixes ONLY that fault. Subtractive only: no
stories added, no elements added, hero / map / numbers / timeline /
DATE CHECK / footer structure all kept.
- **Type enlarged:** card headline 16px -> 17px serif bold; card body
  11px -> 13px sans, leading 11 -> 15; card WHY 9px -> 11px italic;
  card source 8px -> 9px; region label 9px -> 10px; one-liners
  11px -> 12px (row height 11 -> 13); numbers strip 12px -> 13px;
  map heading 12px -> 13px, map labels 9px -> 10px; timeline
  captions 9px -> 10px, now single-line ("HH:MM event").
- **Density cut:** one-liners 17 -> 12 (dropped #17 Canada CONCACAF,
  #18 India U19, #24 India-Pakistan blame, #27 Operation Kyt,
  #29 Kyiv air defence — weakest / duplicative; see stories.md).
  Total stories 30 -> **25** (13 big + 12 one-liners). Labels now
  OFFICIAL 1, REPORTED 18, CLAIM 6. Regions still 7, topics still 12.
- **Breathing room:** card height 76px -> 100px, grid gap 6 -> 8px
  (grid 398-726 -> 368-792); map shrunk 150px -> 128px tall to pay
  for it (MAP_Y0 204, MAP_Y1 332); timeline compressed to one
  caption line (build-time entry dropped — footer carries build
  time); footer/date-check tightened to fit (footer rule 984).
- **Bodies trimmed to fit 2 lines at 13px** (all facts/sources/dates
  unchanged — trims only, full facts stay in stories.md):
  #2 Hormuz (Fujairah detail to ledger), #3 Reko Diq (foreigner
  breakdown to ledger), #5 Verstappen (headline "VERSTAPPEN'S
  FINALE WIN"; "new champion" to ledger), #6 Bitcoin ("on the day"
  dropped), #7 Kyiv (headline "KYIV HIT FOR FOURTH DAY"; "Dec 5-6"
  to ledger), #8 Plateau (headline "PLATEAU RAIDS KILL 72";
  "state" dropped), #9 Red Sea ("Riyadh" to ledger), #10 Gambia
  (headline "GAMBIA'S ELECTION DAY"; "incumbent Adama" to ledger),
  #11 MI6 (reworded, same claim), #12 Bondi (headline "BONDI VIGIL
  ARREST"; "shooting" to ledger), #13 scam raid ("tipped off by
  China" to ledger). WHY trims: #4, #6, #12 shortened for the 11px
  fit (FIT gate caught all three — "WHY: " prefix counted).
  One-liner trims: #14/#15/#19/#20/#21/#22/#26/#28/#30 shortened;
  #16 headline "PREMIER LEAGUE" -> "FOOTBALL"; sources shortened
  only where the headline already names the actor (#20 "CIA
  director" -> "CIA", #22 "Gaza govt" -> "Gaza").
- **Hero UNCHANGED:** identical headline, body, WHY, source,
  illustration (Hamas chief Nafiz Sobaih, verified AP, OFFICIAL).
  **No story added, no fact/source/date changed** on any retained
  story; the 5 dropped one-liners are recorded in stories.md.
- **New output:** `entry.png` 1024x1024 PNG, **224,677 bytes**
  (gate cap 1,048,576).
- **New sha256:**
  `4ac5a66d0441f2f0d7db70a35643c728038d4c6d765385ab4d0b0d4fdafae78b`
- Determinism: two consecutive `python3 render.py` runs produced the
  identical sha256 above (run1/run2 compared with `cmp` — identical).
- **V1 fallback preserved in git:** commit 3baed1b, as-is M4-passed
  entry.png sha256
  `2089320092d94bd6f663a7072e2a12a6a11f5d8e66461e38207c45a27e7a29c0`
  (216,853 bytes). Do NOT rewrite history.
- **300px check (reworked):** `check-300px.png` (LANCZOS downscale)
  inspected visually + 2x nearest-neighbour crops of both halves.
  Result: PASS on the stated bar.
  - Masthead title + date fully readable.
  - Hero headline "ISRAEL KILLS HAMAS MILITARY CHIEF" fully readable.
  - All 12 card headlines clearly readable: FIVE TANKERS ABLAZE,
    MINE HALTED BY ATTACK, CITY VERDICT: CLUB LIED, VERSTAPPEN'S
    FINALE WIN, BITCOIN BACK TO $46,500, KYIV HIT FOR FOURTH DAY,
    PLATEAU RAIDS KILL 72, MISSILE AT RED SEA PORT, GAMBIA'S
    ELECTION DAY, MI6: AI PERIL IS REAL, BONDI VIGIL ARREST,
    120 HELD IN SCAM SWOOP.
  - Numbers strip readable; map pins + region labels visible.
  - Honest remainder: card body text at true 300px is word-readable
    only with effort (distinct lines, clear word gaps, no smudging —
    the fault is reduced, not eliminated at thumbnail scale);
    one-liner bodies, timeline captions, DATE CHECK and footer are
    small-print apparatus, not word-readable at 300px (same as v1,
    not part of the bar).
  - No overlaps anywhere at full size (hero source line sits at the
    navy box edge exactly as in v1 — hero frozen, not touched).

## Build (v1)
- Built: 2026-12-07 02:30–02:55 CST (18:30–18:55 UTC 6 Dec).
- Work dir: `~/workspace/makefun/news-image-20261207-nenkmaulana-route-c/`
- Kit (read-only): `~/workspace/makefun/news-image-20261207-nenkmaulana-kit/`
- Judge model verified in kit RULES.txt: **z-ai/glm-5.3-flash** on OpenRouter.
- Competition: u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202,
  $4, 10 paid places, opened 2026-12-06 16:16:18Z, deadline 2026-12-07 16:15Z.
  Blind rounds: R1 2026-12-07 00:15Z (08:15 CST), R2 08:15Z (16:15 CST),
  final 16:15Z (2026-12-08 00:15 CST).
- Renderer: `python3 render.py` (PIL, deterministic). FIT gate measures
  every text element before drawing; any overflow fails the build.
  Two fresh renders are byte-identical (see below).

## Output
- `entry.png`: 1024x1024 PNG, **216,853 bytes** (gate cap 1,048,576).
- sha256: `2089320092d94bd6f663a7072e2a12a6a11f5d8e66461e38207c45a27e7a29c0`
- Determinism: two consecutive `python3 render.py` runs produced the
  identical sha256 above (run1/run2 compared with `cmp` — identical).

## Counts
- Stories: **30** (13 big illustrated cards incl. hero + 17 one-liners).
- Regions: **7** — Middle East (8), Europe (7), South Asia (4),
  North America (4), Africa (2), Oceania (2), Global markets (1).
  (Per-story region counts: hero Middle East; big cards 2–13 spread
  across Middle East 3, Europe 3, South Asia 2, Africa 2, Oceania 1,
  Global markets 1.)
- Topics: **12** — War, Energy, Security, Sport, Markets, Politics,
  Tech, Crime, Disaster, Humanitarian, Diplomacy, Justice.
- Labels: OFFICIAL 1, REPORTED 21, CLAIM 8.
- Map pins: 13, one per big card; 3 pins use display offsets with a
  leader line to their true spot (Reko Diq, Manchester, Abu Dhabi)
  because the true spots collide at this scale.
- Numbers strip: 8 figures (5 tankers · 72 killed · 8 hostages ·
  958 pages · 114 breaches · 120 arrests · $46,478 BTC · $91.63 Brent).

## 300px check
- `check-300px.png` (entry.png downscaled to 300x300, LANCZOS) inspected
  visually. Result: PASS with the same bar as route A.
  - Masthead title + date fully readable.
  - Hero headline "ISRAEL KILLS HAMAS MILITARY CHIEF" fully readable.
  - Card headlines legible as bold headlines (individual words at the
    limit, as expected for 16px type at 300px — same as route A).
  - Map pins + region labels visible; numbers strip readable.
  - No overlaps, no smudged microtext anywhere at 300px.

## Hard fixes applied (learnings §35/§37)
- 30 stories, big cards ALL carry drawn illustrations (12 pictograms +
  hero skyline/blast scene) — no text-only cards.
- FIT gate + visual 300px check passed (above).
- Clean broadsheet: no overlapping text (a v1 body/WHY overlap was
  caught on visual inspection and fixed by re-laying the card interior).
- Hero mentions no stale year (no 2009, no other year) and shows no
  "expected number" next to a "closing number".
- CLAIM labels on 8/30 cards — every one is a genuine unverified
  assertion (IRGC tanker claim, CIA blockade forecast, WaPo F-16 cause,
  Russian MOD claims x2, Kyiv claims x2, Israel Hamas-rebuilding claim).
  Labels were NOT inflated: verified reports stay REPORTED. (The
  winner's 13/33 CLAIM count is noted; inflating ours would contradict
  the page's own label definitions and the judge's "sourced fact"
  criterion.)
- No question-mark headlines anywhere.
- DATE CHECK box lists the older stories deliberately excluded
  (Hasan 5 Dec, Schumer 6 Dec, Fujian fire 5 Dec, Man City core
  verdict 29 Sep).

## Known gaps for the evening refresh
- Build time is 02:55 CST, so the page is the Dec 6 cycle as seen from
  Asia on Dec 7 morning. Dec 7 daytime results are still pending:
  NFL Sunday games, Tottenham–Arsenal North London derby, Gambia
  election result, any Hormuz/Gaza/Ukraine overnight development.
- RBI repo-rate story (+50bp to 6%) was seen in Dec 7 headlines but
  its decision date could not be pinned to Dec 6/7 from checked
  sources — verify before use, do not add unverified.
- Gambia card (#10) rests on Dec 7 headline roundups; confirm the
  result/turnout in the refresh.
- The map is schematic (equirectangular, not to scale) — labelled so
  on the page. Pin 6 (Bitcoin/markets) is placed at Tokyo as the
  Asian-markets anchor; it is a markets pin, not a Tokyo event.

## Repo
- Public repo: https://github.com/dengzy1998/news-image-20261207-nenkmaulana-route-c
- Entrypoint `main.py` (stdlib only) copies the pre-rendered
  `./entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` after validating
  PNG signature, 1024x1024 cap and 1 MiB cap — same pattern as the
  Dec 6 route A entry (avoids a PIL dependency in the grading sandbox).
- `.makefun/owner.json` carries the account wallet.
- No submission, no duels, no bundle run by this builder — the
  coordinator does S3/M4/submit.
