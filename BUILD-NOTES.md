# BUILD-NOTES.md — news-image-20261207 route C (map-led edition)

## Build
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
