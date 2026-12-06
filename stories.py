# news-image-20261207, route C — map-led edition.
# LEGIBILITY REWORK (round 1), 2026-12-07 ~02:45 CST (18:45 UTC 6 Dec).
# M8 REFRESH (round 2), 2026-12-07 ~06:15 CST (22:15 UTC 6 Dec):
# Gambia #10 vote->result, derby into #16, chess G10 replaces #19,
# NFL finals replace #25; timeline +2, numbers strip +Barrow 39.3%.
# 25 stories: 13 big illustrated cards (hero + 12) + 12 one-liners.
# Counts now: OFFICIAL 2, REPORTED 17, CLAIM 6; regions 7; topics 10
# (Disaster + Justice left with #19/#25 — see stories.md).
# Every story verified live on 2026-12-07 via web search; see stories.md
# for the per-story source + date ledger and the dropped-story list.
# Date rule: the competition is about Monday 7 Dec 2026. Built at
# 02:30 CST 7 Dec (= 18:30 UTC 6 Dec), so the page covers the Dec 6
# daytime/evening cycle that IS Dec 7 in Asia, plus Dec 7-dated items
# already published. Each story's date below is when it happened or
# was first reported. The evening refresh swaps in Dec 7 daytime news.
# Labels: OFFICIAL = government/court/UN statement, or confirmed by
# both sides; REPORTED = named outlet; CLAIM = asserted, not
# independently verified.
# Text budgets (FIT gate): card headline <= 24 chars at 17px, body <= 70
# chars (2 lines at 13px), why <= 46 chars at 11px; one-liner composed
# line <= 488px at 12px. Rework: card body 11px -> 13px, card height
# 76px -> 100px, one-liners 11px -> 12px, timeline captions single-line.

STORIES = [
    # ---- HERO (id 1): confirmed outcome, both sides ----
    dict(
        id=1, kind="big",
        headline="ISRAEL KILLS HAMAS MILITARY CHIEF",
        body="Nafiz Sobaih, head of Hamas's military wing, was killed in a "
             "pre-dawn Gaza City strike. Hamas confirmed it; six died in all.",
        why="Third military chief killed since Sinwar — ceasefire under strain.",
        region="Middle East", topic="War",
        label="OFFICIAL", source="AP / Israel + Hamas, 6 Dec",
        icon="blast",
    ),
    # ---- BIG CARDS (ids 2-13) ----
    dict(
        id=2, kind="big",
        headline="FIVE TANKERS ABLAZE",
        body="Five tankers caught fire in Hormuz, Iran's Guards say; "
             "one was struck.",
        why="Brent $91.63 — 26% above pre-war.",
        region="Middle East", topic="Energy",
        label="CLAIM", source="IRGC / UKMTO, 6 Dec",
        icon="ship",
    ),
    dict(
        id=3, kind="big",
        headline="MINE HALTED BY ATTACK",
        body="Barrick halted Reko Diq after militants killed 8 hostages.",
        why="A blow to Pakistan's mining ambitions.",
        region="South Asia", topic="Security",
        label="REPORTED", source="AP / Barrick, 6 Dec",
        icon="mine",
    ),
    dict(
        id=4, kind="big",
        headline="CITY VERDICT: CLUB LIED",
        body="Full 958-page ruling: City guilty of 114 breaches; "
             "top bosses lied.",
        why="£831m disguised — no sanction yet.",
        region="Europe", topic="Sport",
        label="REPORTED", source="Premier League / AP, 6 Dec",
        icon="gavel",
    ),
    dict(
        id=5, kind="big",
        headline="VERSTAPPEN'S FINALE WIN",
        body="Verstappen passed Piastri late to win in Abu Dhabi; "
             "Antonelli third.",
        why="McLaren took 3rd by a single point.",
        region="Middle East", topic="Sport",
        label="REPORTED", source="F1 / Reuters, 6 Dec",
        icon="car",
    ),
    dict(
        id=6, kind="big",
        headline="BITCOIN BACK TO $46,500",
        body="Bitcoin hit $46,478 Sunday, up 4.7%, off Saturday's "
             "$40,800 low.",
        why="Quantum-scare sell-off cools — for now.",
        region="Global markets", topic="Markets",
        label="REPORTED", source="Finnhub / Binance, 6 Dec",
        icon="coin",
    ),
    dict(
        id=7, kind="big",
        headline="KYIV HIT FOR FOURTH DAY",
        body="Strike on Kyiv's CHPP-6 plant cut power and heat; "
             "12 killed in raids.",
        why="UN: 33 killed in three regions since Dec 1.",
        region="Europe", topic="War",
        label="REPORTED", source="Kyiv mayor / UN, 6 Dec",
        icon="pylon",
    ),
    dict(
        id=8, kind="big",
        headline="PLATEAU RAIDS KILL 72",
        body="Gunmen killed at least 72 in three days of raids on "
             "Plateau villages.",
        why="No group claimed it; 1,000+ homes razed.",
        region="Africa", topic="Security",
        label="REPORTED", source="AP / Amnesty, 6 Dec",
        icon="houses",
    ),
    dict(
        id=9, kind="big",
        headline="MISSILE AT RED SEA PORT",
        body="Saudi says a Houthi missile targeted a Red Sea port; "
             "drones downed.",
        why="The Yemen war reaches Saudi ports.",
        region="Middle East", topic="War",
        label="REPORTED", source="Saudi coalition, 6 Dec",
        icon="missile",
    ),
    dict(
        id=10, kind="big",
        headline="BARROW WINS THIRD TERM",
        body="Barrow won 39.3%, beating Darboe's 34.5%.",
        why="Third term sealed by 37,552 votes.",
        region="Africa", topic="Politics",
        label="OFFICIAL", source="IEC / Reuters, 6 Dec",
        icon="ballot",
    ),
    dict(
        id=11, kind="big",
        headline="MI6: AI PERIL IS REAL",
        body="MI6 chief warned at Doha of AI's potentially catastrophic "
             "risks.",
        why="But war with Russia is not 'inexorable'.",
        region="Europe", topic="Tech",
        label="REPORTED", source="MI6 / Doha Forum, 6 Dec",
        icon="chip",
    ),
    dict(
        id=12, kind="big",
        headline="BONDI VIGIL ARREST",
        body="Police held a man, 32, at Bondi hours before a vigil "
             "for 16 victims.",
        why="Thousands gathered to remember.",
        region="Oceania", topic="Security",
        label="REPORTED", source="Police / Reuters, 6 Dec",
        icon="beach",
    ),
    dict(
        id=13, kind="big",
        headline="120 HELD IN SCAM SWOOP",
        body="Sri Lanka held 120 foreigners in a Colombo cyber-scam "
             "raid.",
        why="Scam networks are shifting to Sri Lanka.",
        region="South Asia", topic="Crime",
        label="REPORTED", source="AFP / Sri Lanka police, 6 Dec",
        icon="laptop",
    ),
    # ---- ONE-LINERS (ids 14-30) ----
    dict(
        id=14, kind="one-liner",
        headline="H-1B AUDIT",
        body="US audits H-1B and PERM schemes",
        why="", region="North America", topic="Politics",
        label="REPORTED", source="US govt",
    ),
    dict(
        id=15, kind="one-liner",
        headline="WALTZ",
        body="Trump names Waltz press secretary",
        why="", region="North America", topic="Politics",
        label="REPORTED", source="White House",
    ),
    dict(
        id=16, kind="one-liner",
        headline="FOOTBALL",
        body="Spurs 1-1 Arsenal; Chelsea 3-0 Liverpool",
        why="", region="Europe", topic="Sport",
        label="REPORTED", source="EPL",
    ),
    # #17 CANADA (CONCACAF title) and #18 INDIA U19 dropped in the
    # legibility rework: minor sport results, weakest one-liners.
    # M8 REFRESH (2026-12-07 ~06:15 CST): #19 SHARK ATTACK dropped for
    # chess Game 10 (Gukesh-Sindarov drawn 43 moves, Sindarov leads 6-4;
    # Lichess, 6 Dec) — a named M8 pending item, bigger than a
    # single-source shark report. Disaster topic leaves the page.
    dict(
        id=19, kind="one-liner",
        headline="CHESS G10",
        body="Gukesh-Sindarov draw; Sindarov leads 6-4",
        why="", region="Europe", topic="Sport",
        label="REPORTED", source="Lichess",
    ),
    dict(
        id=20, kind="one-liner",
        headline="RATCLIFFE",
        body="Blockade zeroes Iran oil income by month-end",
        why="", region="North America", topic="War",
        label="CLAIM", source="CIA",
    ),
    dict(
        id=21, kind="one-liner",
        headline="F-16 DOWNING",
        body="Iranian missile likely downed jet",
        why="", region="Middle East", topic="War",
        label="CLAIM", source="WaPo",
    ),
    dict(
        id=22, kind="one-liner",
        headline="GAZA STORMS",
        body="Rain floods 12 camps, 4,000 displaced",
        why="", region="Middle East", topic="Humanitarian",
        label="REPORTED", source="Gaza",
    ),
    dict(
        id=23, kind="one-liner",
        headline="ARAGHCHI",
        body="Iran ready for a negotiated deal",
        why="", region="Middle East", topic="Diplomacy",
        label="REPORTED", source="Iran FM",
    ),
    # #24 INDIA-PAKISTAN dropped in the legibility rework: thin
    # single-sourced blame item, duplicative of #23 diplomacy.
    # M8 REFRESH: #25 MANGIONE dropped for NFL Week 13 early finals
    # (49ers 33-23 Giants; Bears 27-9 Jaguars; also Lions 20-12,
    # Browns 27-10, Packers 33-20, Titans 27-20, Bucs 20-12;
    # Democrat & Chronicle / Sportradar, 6 Dec). Justice topic leaves
    # the page. Late games (Eagles-Cardinals etc.) + SNF/MNF were
    # still unplayed at refresh time — NOT on the page, no placeholder.
    dict(
        id=25, kind="one-liner",
        headline="NFL WEEK 13",
        body="49ers 33-23 Giants; Bears 27-9 Jaguars",
        why="", region="North America", topic="Sport",
        label="REPORTED", source="NFL",
    ),
    dict(
        id=26, kind="one-liner",
        headline="RUSSIAN SHIP",
        body="Moscow: arms ship hit off Odesa",
        why="", region="Europe", topic="War",
        label="CLAIM", source="Russian MOD",
    ),
    # #27 OPERATION KYT dropped in the legibility rework: Ukrainian
    # self-claim duplicating the Ukraine theme (big #7 + claims
    # #26/#28); #29 KYIV AIR DEFENCE dropped: drone-count claim
    # duplicating #28.
    dict(
        id=28, kind="one-liner",
        headline="DRONE WAR",
        body="Russia: 417 Ukrainian drones downed",
        why="", region="Europe", topic="War",
        label="CLAIM", source="Russian MOD",
    ),
    dict(
        id=30, kind="one-liner",
        headline="HAMAS REBUILDING",
        body="Hamas rebuilding despite ceasefire",
        why="", region="Middle East", topic="War",
        label="CLAIM", source="Israel",
    ),
]

# Map pins: (lon, lat) per big-card id. Schematic, not to scale.
MAP_PINS = {
    1: (35.5, 31.5),    # Gaza
    2: (56.5, 26.5),    # Strait of Hormuz
    3: (62.0, 29.0),    # Reko Diq
    4: (-2.2, 53.5),    # Manchester
    5: (54.4, 24.5),    # Abu Dhabi
    6: (139.7, 35.7),   # Tokyo (markets)
    7: (30.5, 50.4),    # Kyiv
    8: (9.0, 9.9),      # Plateau, Nigeria
    9: (41.0, 16.7),    # Farasan / Red Sea
    10: (-16.6, 13.5),  # Banjul, Gambia
    11: (-0.1, 51.5),   # London
    12: (151.3, -33.9), # Sydney / Bondi
    13: (79.9, 6.9),    # Colombo
}

# Timeline: when the news broke, all times UTC, 6 Dec 2026.
# Single-line entries: "HH:MM event" (the build-time entry was dropped
# in the legibility rework — the footer already carries build time).
TIMELINE = [
    "08:53 Mine halted",
    "14:27 City verdict",
    "14:30 Verstappen win",
    "14:55 Sobaih killed",
    "17:08 Barrow wins",
    "18:01 Bitcoin $46,478",
    "19:49 Chess draw",
]

DATE_CHECK = [
    "Hasan's Fort Hood execution was 5 Dec — yesterday's hero, not today's news. "
    "Schumer's 2028 retirement was announced 6 Dec, in yesterday's page.",
    "The Fujian tunnel fire (26 killed) was 5 Dec. Man City's guilty verdict was "
    "first given 29 Sep — only the full 958-page ruling is 6 Dec news.",
]

FOOTER = [
    "SOURCES: AP · Reuters · AFP · F1 · Finnhub/Binance · Premier League · Barrick · "
    "UKMTO · IRGC · MI6 · The Hindu · Washington Post — full ledger: stories.md.",
    "OFFICIAL = government / court / UN statement, or confirmed by both sides. "
    "REPORTED = named news outlet. CLAIM = asserted, not independently verified.",
    "MONDAY 7 DECEMBER 2026 — M8 refresh built 7 Dec, 06:15 CST (22:15 UTC 6 Dec): "
    "Gambia result, derby, chess G10, NFL finals in; SNF/MNF still to play.",
]
