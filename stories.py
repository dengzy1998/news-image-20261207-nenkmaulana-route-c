# news-image-20261207, route C — map-led edition.
# Fresh build, 2026-12-07 ~02:30 CST (18:30 UTC 6 Dec).
# 30 stories: 13 big illustrated cards (hero + 12) + 17 one-liners.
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
# Text budgets (FIT gate): card headline <= 24 chars, body <= 78 chars
# (2 lines), why <= 46 chars; one-liner composed line <= 488px at 11px.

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
        body="Iran's Guards say five tankers caught fire in Hormuz; "
             "one hit off Fujairah.",
        why="Brent $91.63 — 26% above pre-war.",
        region="Middle East", topic="Energy",
        label="CLAIM", source="IRGC / UKMTO, 6 Dec",
        icon="ship",
    ),
    dict(
        id=3, kind="big",
        headline="MINE HALTED BY ATTACK",
        body="Barrick halted Reko Diq after militants killed 8 hostages, "
             "incl. 3 foreigners.",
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
        why="£831m disguised funding — no sanction yet.",
        region="Europe", topic="Sport",
        label="REPORTED", source="Premier League / AP, 6 Dec",
        icon="gavel",
    ),
    dict(
        id=5, kind="big",
        headline="VERSTAPPEN'S LAST-LAP WIN",
        body="Verstappen passed Piastri late to win in Abu Dhabi; "
             "new champion Antonelli third.",
        why="McLaren took constructors' 3rd by one point.",
        region="Middle East", topic="Sport",
        label="REPORTED", source="F1 / Reuters, 6 Dec",
        icon="car",
    ),
    dict(
        id=6, kind="big",
        headline="BITCOIN BACK TO $46,500",
        body="Bitcoin hit $46,478 Sunday, up 4.7% on the day, off "
             "Saturday's $40,800 low.",
        why="The quantum-scare sell-off cools — for now.",
        region="Global markets", topic="Markets",
        label="REPORTED", source="Finnhub / Binance, 6 Dec",
        icon="coin",
    ),
    dict(
        id=7, kind="big",
        headline="KYIV HIT FOR A FOURTH DAY",
        body="A strike on Kyiv's CHPP-6 plant cut power and heat; "
             "12 killed in Dec 5-6 raids.",
        why="UN: 33 killed in three regions since Dec 1.",
        region="Europe", topic="War",
        label="REPORTED", source="Kyiv mayor / UN, 6 Dec",
        icon="pylon",
    ),
    dict(
        id=8, kind="big",
        headline="72 KILLED IN PLATEAU RAIDS",
        body="Gunmen killed at least 72 in three days of raids on "
             "Plateau state villages.",
        why="No group claimed it; 1,000+ homes razed.",
        region="Africa", topic="Security",
        label="REPORTED", source="AP / Amnesty, 6 Dec",
        icon="houses",
    ),
    dict(
        id=9, kind="big",
        headline="MISSILE AT RED SEA PORT",
        body="Saudi says a Houthi missile targeted a Red Sea port; "
             "Riyadh drones downed.",
        why="The Yemen war reaches Saudi ports.",
        region="Middle East", topic="War",
        label="REPORTED", source="Saudi coalition, 6 Dec",
        icon="missile",
    ),
    dict(
        id=10, kind="big",
        headline="GAMBIA ELECTS PRESIDENT",
        body="Gambia voted for president; incumbent Adama Barrow seeks "
             "a third term.",
        why="A test of West Africa's democratic run.",
        region="Africa", topic="Politics",
        label="REPORTED", source="Dec 7 headlines, 7 Dec",
        icon="ballot",
    ),
    dict(
        id=11, kind="big",
        headline="MI6: AI PERIL IS REAL",
        body="Britain's spy chief warned at Doha that AI poses "
             "potentially catastrophic risks.",
        why="But war with Russia is not 'inexorable'.",
        region="Europe", topic="Tech",
        label="REPORTED", source="MI6 / Doha Forum, 6 Dec",
        icon="chip",
    ),
    dict(
        id=12, kind="big",
        headline="ARREST BEFORE BONDI VIGIL",
        body="Police held a man, 32, at Bondi hours before a vigil "
             "for the 16 shooting victims.",
        why="Thousands gathered to remember the victims.",
        region="Oceania", topic="Security",
        label="REPORTED", source="Police / Reuters, 6 Dec",
        icon="beach",
    ),
    dict(
        id=13, kind="big",
        headline="120 HELD IN SCAM SWOOP",
        body="Sri Lanka held 120 foreigners in a Colombo cyber-scam "
             "raid, tipped off by China.",
        why="Scam networks are shifting to Sri Lanka.",
        region="South Asia", topic="Crime",
        label="REPORTED", source="AFP / Sri Lanka police, 6 Dec",
        icon="laptop",
    ),
    # ---- ONE-LINERS (ids 14-30) ----
    dict(
        id=14, kind="one-liner",
        headline="H-1B AUDIT",
        body="US audits H-1B visa and PERM schemes",
        why="", region="North America", topic="Politics",
        label="REPORTED", source="US govt",
    ),
    dict(
        id=15, kind="one-liner",
        headline="WALTZ",
        body="Trump names Mike Waltz press secretary",
        why="", region="North America", topic="Politics",
        label="REPORTED", source="White House",
    ),
    dict(
        id=16, kind="one-liner",
        headline="PREMIER LEAGUE",
        body="Chelsea 3-0 Liverpool; Man Utd 3-1 Coventry",
        why="", region="Europe", topic="Sport",
        label="REPORTED", source="EPL",
    ),
    dict(
        id=17, kind="one-liner",
        headline="CANADA",
        body="Win CONCACAF women's title, 3-1 over Jamaica",
        why="", region="North America", topic="Sport",
        label="REPORTED", source="CONCACAF",
    ),
    dict(
        id=18, kind="one-liner",
        headline="INDIA U19",
        body="Women seal 5-0 T20 series over England",
        why="", region="South Asia", topic="Sport",
        label="REPORTED", source="BCCI",
    ),
    dict(
        id=19, kind="one-liner",
        headline="SHARK ATTACK",
        body="Surfer killed off south-east Australia",
        why="", region="Oceania", topic="Disaster",
        label="REPORTED", source="Police",
    ),
    dict(
        id=20, kind="one-liner",
        headline="RATCLIFFE",
        body="Blockade zeroes Iran oil income by month-end",
        why="", region="North America", topic="War",
        label="CLAIM", source="CIA director",
    ),
    dict(
        id=21, kind="one-liner",
        headline="F-16 DOWNING",
        body="WaPo: Iranian missile likely downed jet",
        why="", region="Middle East", topic="War",
        label="CLAIM", source="WaPo",
    ),
    dict(
        id=22, kind="one-liner",
        headline="GAZA STORMS",
        body="Rain floods 12 tent camps, 4,000 displaced",
        why="", region="Middle East", topic="Humanitarian",
        label="REPORTED", source="Gaza govt",
    ),
    dict(
        id=23, kind="one-liner",
        headline="ARAGHCHI",
        body="Iran ready for a negotiated deal",
        why="", region="Middle East", topic="Diplomacy",
        label="REPORTED", source="Iran FM",
    ),
    dict(
        id=24, kind="one-liner",
        headline="INDIA-PAKISTAN",
        body="Delhi blames Islamabad over Balochistan",
        why="", region="South Asia", topic="Diplomacy",
        label="REPORTED", source="The Hindu",
    ),
    dict(
        id=25, kind="one-liner",
        headline="MANGIONE",
        body="Seeks maximum 25-year sentence",
        why="", region="North America", topic="Justice",
        label="REPORTED", source="Court filing",
    ),
    dict(
        id=26, kind="one-liner",
        headline="RUSSIAN SHIP",
        body="Moscow says it hit arms ship off Odesa",
        why="", region="Europe", topic="War",
        label="CLAIM", source="Russian MOD",
    ),
    dict(
        id=27, kind="one-liner",
        headline="OPERATION KYT",
        body="Kyiv claims 800 sq km retaken in 10 months",
        why="", region="Europe", topic="War",
        label="CLAIM", source="Ukraine",
    ),
    dict(
        id=28, kind="one-liner",
        headline="DRONE WAR",
        body="Russia claims 417 Ukrainian drones downed",
        why="", region="Europe", topic="War",
        label="CLAIM", source="Russian MOD",
    ),
    dict(
        id=29, kind="one-liner",
        headline="KYIV AIR DEFENCE",
        body="Ukraine claims 117 of 127 drones downed",
        why="", region="Europe", topic="War",
        label="CLAIM", source="Kyiv",
    ),
    dict(
        id=30, kind="one-liner",
        headline="HAMAS REBUILDING",
        body="Israel: Hamas rebuilding despite ceasefire",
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
TIMELINE = [
    ("08:53 UTC", "Barrick halts\nReko Diq mine"),
    ("14:27 UTC", "Man City full\n958-page verdict"),
    ("14:30 UTC", "Verstappen wins\nAbu Dhabi finale"),
    ("14:55 UTC", "Hamas chief killing\nreported by AP"),
    ("18:01 UTC", "Bitcoin $46,478\non Binance"),
    ("18:30 UTC", "Page built\n02:30 CST 7 Dec"),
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
    "MONDAY 7 DECEMBER 2026 — Built 7 Dec 2026, 02:30 CST (18:30 UTC 6 Dec). "
    "Evening refresh: swap in Dec 7 daytime results before the final round.",
]
