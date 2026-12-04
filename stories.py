"""Real data for the news-image edition of Friday 4 December 2026.

Every story below happened, or was first reported, on 4 Dec 2026 in some
time zone, except the scheduled items, which are framed as "today" with
consensus or expectation only -- no invented outcomes. Items that primary
sources date to 3 Dec or earlier were dropped by the builder after
spot-checking (see the build report) and now live only in DATE_CHECK.

Structure (one dict per story -- the single source of truth):
  n       story number (1..N, sequential)
  region  one of the 10 region names in draw.py REGION_COLORS
  field   granular beat, used to count distinct fields
  place   dateline place, UPPER CASE
  headline
  detail  one or two sentences; must support every word of the headline
  source  outlet(s) that reported it
  lon, lat  real longitude/latitude of the place (for the map pins)
  scene   key of a painter in draw.py SCENES (None = ALSO list only)
  banner / banner_sub / caption  short overlay texts for drawn cards
  why     "WHY IT MATTERS" line -- leads only

Counts in the masthead, region chips and map legend are COMPUTED from
this list by draw.py -- never typed by hand. The layout solver may trim
ALSO items from the bottom; counts then follow what is actually shown.
"""

DAY_NAME = "Friday 4 December 2026"
DAY_SHORT = "FRI 4 DEC 2026"
# Subline under the giant date: the three lead stories, separated by " · ".
DEK = ("Kim rides home from Beijing \u00b7 Milei takes the Mercosur chair "
       "\u00b7 Sindarov 5\u20133 up in Geneva")

STORIES = [
    # ---------------- 3 leads (drawn, with WHY IT MATTERS) ----------------
    dict(n=1, region="EAST ASIA", field="diplomacy",
         place="PYONGYANG, N. KOREA",
         headline="KIM HEADS HOME AFTER CHINA VISIT",
         detail=("Kim rides home by armoured train at dawn after the "
                 "first China state visit in 44 years."),
         source="Reuters / KCNA", lon=126.5, lat=40.0, scene="train",
         banner="FIRST STATE VISIT IN 44 YEARS",
         banner_sub="Dawn crossing \u00b7 Friday",
         caption="KCNA report \u00b7 Reuters",
         why=("A historic 44-year first: the Beijing\u2013Pyongyang axis "
              "is reaffirmed at the highest level."),
         badge="OFFICIAL"),
    dict(n=2, region="LATIN AMERICA", field="trade",
         place="MONTEVIDEO, URUGUAY",
         headline="MILEI TAKES MERCOSUR CHAIR",
         detail=("Milei takes the chair in Montevideo; the first "
                 "Lula\u2013Milei meeting since tensions flared."),
         source="Reuters / MercoPress", lon=-56.2, lat=-34.9,
         scene="summit",
         banner="69TH SUMMIT", banner_sub="Leaders meet today",
         caption="Summit factbox \u00b7 Reuters",
         why=("South America's trade bloc is tested by Argentina's US deal "
              "and Brazil's tougher trade rules."),
         badge="REPORTED"),
    dict(n=3, region="EUROPE", field="sport",
         place="GENEVA, SWITZERLAND",
         headline="SINDAROV 5\u20133 UP, TITLE IN SIGHT",
         detail=("Sindarov leads champion Gukesh 5\u20133; 2.5 points from "
                 "seven games would take the title."),
         source="Chess.com", lon=6.1, lat=46.2, scene="chess",
         banner="GAME 9 TODAY", banner_sub="Sindarov has White",
         caption="Score after Game 8 \u00b7 Chess.com",
         why=("The world chess title could be decided this weekend after "
              "eight games in Geneva."),
         badge="REPORTED"),
    # ---------------- 10 drawn cards (4-13) ----------------
    dict(n=4, region="SOUTH ASIA", field="markets",
         place="MUMBAI, INDIA",
         headline="RBI DECIDES TODAY ON RATES",
         detail=("Consensus: a 25bp hike to 5.75%. Inflation tops 6%."),
         source="Reuters poll", lon=72.9, lat=19.1, scene="bank",
         banner="DECISION 10:00 IST", banner_sub="Consensus: +25bp",
         caption="Poll of economists \u00b7 Reuters",
         badge="REPORTED"),
    dict(n=5, region="N. AMERICA", field="labour",
         place="WASHINGTON, US",
         headline="US PAYROLLS DUE AT 13:30 UTC",
         detail=("Jobs data lands at 8:30 ET; claims hit a 57-year low."),
         source="Reuters", lon=-77.0, lat=38.9, scene="chart",
         banner="JOBS DATA TODAY", banner_sub="8:30 ET \u00b7 13:30 UTC",
         caption="Trading Day \u00b7 Reuters",
         badge="REPORTED"),
    dict(n=6, region="N. AMERICA", field="crypto",
         place="NEW YORK, US",
         headline="BITCOIN ROUT DEEPENS",
         detail=("Bitcoin $52,165, down 11.4%; gold up 2.4% to $3,768.60."),
         source="Yahoo Finance", lon=-74.0, lat=40.7, scene="coin",
         banner="CRYPTO ROUT", banner_sub="Friday morning",
         caption="Market data \u00b7 Yahoo Finance",
         badge="CONFIRMED"),
    dict(n=7, region="MIDDLE EAST", field="trade",
         place="TEHRAN, IRAN",
         headline="ECO SUMMIT CLOSES IN TEHRAN",
         detail=("Ten members back a 2035 roadmap and ECOTA trade talks."),
         source="Al Jazeera", lon=51.4, lat=35.7, scene="flags",
         banner="10 MEMBERS", banner_sub="Roadmap 2035",
         caption="Summit close \u00b7 Al Jazeera",
         badge="REPORTED"),
    dict(n=8, region="UK", field="sport",
         place="YORK, ENGLAND",
         headline="TRUMP FACES O'SULLIVAN IN YORK",
         detail=("QF at 13:00 GMT; 10 UK titles between the pair."),
         source="BBC Sport", lon=-1.1, lat=53.96, scene="snooker",
         banner="QF 13:00 GMT", banner_sub="Best of 11 frames",
         caption="Draw \u00b7 BBC Sport",
         badge="REPORTED"),
    dict(n=9, region="SOUTH ASIA", field="entertainment",
         place="ISLAMABAD, PAKISTAN",
         headline="NETFLIX'S FIRST PAKISTANI SERIES",
         detail=("First Pakistani original debuts today in 191 "
                 "territories."),
         source="A47 News", lon=73.1, lat=33.7, scene="tv",
         banner="PREMIERES TODAY", banner_sub="191 territories",
         caption="Streaming debut \u00b7 A47 News",
         badge="REPORTED"),
    dict(n=10, region="S & SE ASIA", field="diplomacy",
         place="IPOH, MALAYSIA",
         headline="WONG, ANWAR OPEN IPOH RETREAT",
         detail=("Singapore's PM in Ipoh for the 13th leaders' retreat."),
         source="Bernama", lon=101.1, lat=4.6, scene="retreat",
         banner="13TH RETREAT", banner_sub="4\u20135 December",
         caption="Leaders' retreat \u00b7 Bernama",
         badge="REPORTED"),
    dict(n=11, region="OCEANIA", field="infrastructure",
         place="SYDNEY, AUSTRALIA",
         headline="NBN AWARDS A$690M FIBRE DEALS",
         detail=("Downer, ServiceStream and Ventia win fibre upgrades."),
         source="Australian Herald", lon=151.2, lat=-33.9, scene="fibre",
         banner="A$690M", banner_sub="Five-year term",
         caption="Contracts \u00b7 Australian Herald",
         badge="CONFIRMED"),
    dict(n=12, region="OCEANIA", field="society",
         place="CANBERRA, AUSTRALIA",
         headline="1 IN 3 WORKERS FACE ONLINE ABUSE",
         detail=("eSafety: 34% of workers abused online; only 15% report "
                 "it."),
         source="eSafety / medianet", lon=149.1, lat=-35.3, scene="phone",
         banner="34% ABUSED", banner_sub="15% report it",
         caption="National survey \u00b7 eSafety",
         badge="OFFICIAL"),
    dict(n=13, region="OCEANIA", field="business",
         place="MELBOURNE, AUSTRALIA",
         headline="ACCC CLEARS CLEANAWAY BID",
         detail=("ACCC signals Sedum's bid needs no notification."),
         source="Samso", lon=145.0, lat=-37.8, scene="truck",
         banner="TAKEOVER BID", banner_sub="ACCC determination",
         caption="Market update \u00b7 Samso",
         badge="REPORTED"),
    # ---------------- ALSO list (14-41, text only) ----------------
    dict(n=14, region="N. AMERICA", field="labour", place="Ottawa",
         headline="Canada jobs data due 8:30 ET",
         detail="Statistics Canada releases November employment.",
         source="Reuters", lon=-75.7, lat=45.4, scene=None),
    dict(n=15, region="EUROPE", field="markets", place="Frankfurt",
         headline="ECB chief economist Lane speaks today",
         detail="Philip Lane speaks on Friday.",
         source="Reuters", lon=8.7, lat=50.1, scene=None),
    dict(n=16, region="OCEANIA", field="markets", place="Sydney",
         headline="ASX futures point flat-positive at 9,154",
         detail="December futures point about 0.1% higher.",
         source="Samso", lon=151.2, lat=-33.9, scene=None),
    dict(n=17, region="OCEANIA", field="sport", place="Perth",
         headline="WBBL: Scorchers beat Heat in Super Over",
         detail="Reported Friday; final vs Sydney Sixers.",
         source="Australian Herald", lon=115.9, lat=-31.9, scene=None),
    dict(n=18, region="OCEANIA", field="sport", place="Melbourne",
         headline="Leishman leads Australian Open with 66",
         detail="Reported Friday; first-round lead.",
         source="Australian Herald", lon=145.0, lat=-37.8, scene=None),
    dict(n=19, region="SOUTH ASIA", field="education", place="New Delhi",
         headline="CAT 2026 answer key released in India",
         detail="IIM Indore releases the provisional key.",
         source="Jagran Josh", lon=77.2, lat=28.6, scene=None),
    dict(n=20, region="LATIN AMERICA", field="culture", place="Xiamen",
         headline="UNESCO lists Magdalena River fishing as heritage",
         detail="Declared at the Xiamen committee session.",
         source="UNESCO", lon=118.1, lat=24.5, scene=None),
    dict(n=21, region="LATIN AMERICA", field="crime", place="Itag\u00fc\u00ed",
         headline="Ecuador captures \u201cJoel\u201d in Colombia",
         detail="Reported Friday; capture was 3 Dec.",
         source="News Ecuador", lon=-75.6, lat=6.2, scene=None),
    dict(n=22, region="LATIN AMERICA", field="press freedom",
         place="Washington",
         headline="IACHR condemns murder of journalist Beltr\u00e1n",
         detail="Reported Friday; the murder was 3 Dec.",
         source="IACHR", lon=-77.0, lat=38.9, scene=None),
    dict(n=23, region="AFRICA", field="politics", place="Nairobi",
         headline="Kenya court allows case vs electoral chief",
         detail="High Court approves the urgent case; Ruto defends him.",
         source="Kenya News", lon=36.8, lat=-1.3, scene=None),
    dict(n=24, region="AFRICA", field="education", place="Nairobi",
         headline="Kenya: 70% of Grade 11 textbooks unprinted",
         detail="Publishers cite Sh7bn in unpaid government bills.",
         source="Kenya News", lon=36.8, lat=-1.3, scene=None),
    dict(n=25, region="AFRICA", field="education", place="Nairobi",
         headline="Kenya lowers teacher-diploma entry grade C+ to C",
         detail="Teachers Service Commission cuts the minimum grade.",
         source="Kenya News", lon=36.8, lat=-1.3, scene=None),
    dict(n=26, region="EUROPE", field="politics", place="Bucharest",
         headline="Romania: Dan rejects corruption-speech reading",
         detail="President says his National Day speech did not excuse it.",
         source="News Romania", lon=26.1, lat=44.4, scene=None),
    dict(n=27, region="EUROPE", field="health", place="Bucharest",
         headline="Romania: 20 new clinic inspections after fake billing",
         detail="Health minister orders inspections of public, private clinics.",
         source="News Romania", lon=26.1, lat=44.4, scene=None),
    dict(n=28, region="EUROPE", field="migration", place="Sibiu",
         headline="Romania: 18% plan to emigrate, 37% want return",
         detail="Sibiu study of emigration intentions.",
         source="News Romania", lon=24.1, lat=45.8, scene=None),
    dict(n=29, region="EUROPE", field="infrastructure", place="Bra\u0219ov",
         headline="Romania: 98.7m-lei A13 highway study contract",
         detail="Feasibility study for the Bra\u0219ov\u2013Bac\u0103u motorway.",
         source="News Romania", lon=25.6, lat=45.7, scene=None),
    dict(n=30, region="EUROPE", field="consumer", place="Copenhagen",
         headline="Denmark: charges over TikTok ad with 7-year-old",
         detail="Consumer Ombudsman files criminal charges.",
         source="Denmark News", lon=12.6, lat=55.7, scene=None),
    dict(n=31, region="EUROPE", field="health", place="Copenhagen",
         headline="Denmark: DKK 600m dental care 2027, pay upfront",
         detail="Patients pay first, then claim the money back.",
         source="Denmark News", lon=12.6, lat=55.7, scene=None),
    dict(n=32, region="EUROPE", field="international law", place="The Hague",
         headline="Dutch minister urges 125 states to defend ICC",
         detail="Call to back the court amid a US sanctions threat.",
         source="News Netherlands", lon=4.3, lat=52.1, scene=None),
    dict(n=33, region="EAST ASIA", field="politics", place="Nagoya",
         headline="Omura bids for fifth term as Aichi governor",
         detail="Governor Hideaki Omura announces his re-election bid.",
         source="Japan Issue", lon=136.9, lat=35.2, scene=None),
    dict(n=34, region="EAST ASIA", field="business", place="Tokyo",
         headline="Cool Japan body faces dissolution call",
         detail="Ministry panel urges the body be wound up over deficits.",
         source="Japan Issue", lon=139.7, lat=35.7, scene=None),
    dict(n=35, region="UK", field="education", place="London",
         headline="UK: Ofsted chief warns of regional inequality",
         detail="Disadvantaged children left behind, inspector warns.",
         source="UK Issue", lon=-0.1, lat=51.5, scene=None),
    dict(n=36, region="UK", field="royals", place="London",
         headline="UK: King Charles, Idris Elba in Netflix film",
         detail="Documentary marks 50 years of the King's Trust.",
         source="UK Issue", lon=-0.1, lat=51.5, scene=None),
    dict(n=37, region="S & SE ASIA", field="climate", place="Shah Alam",
         headline="Selangor reviews permits after Setia Alam floods",
         detail="State reviews approvals; federal river dredging begins.",
         source="Malaysia News", lon=101.5, lat=3.1, scene=None),
    dict(n=38, region="EAST ASIA", field="business", place="Seoul",
         headline="SK Group unveils 2027 revamp, 112 new executives",
         detail="Restructuring focused on AI and energy growth.",
         source="Korea News", lon=127.0, lat=37.5, scene=None),
    dict(n=39, region="AFRICA", field="politics", place="Lilongwe",
         headline="Malawi president \u201capplies\u201d for SA residency",
         detail="Reportedly; single source, unconfirmed.",
         source="Zambian Observer", lon=33.8, lat=-13.9, scene=None),
    dict(n=40, region="S & SE ASIA", field="society", place="Jakarta",
         headline="Indonesia: psychologists say bullying systemic",
         detail="Bullying seen as systemic, not individual misconduct.",
         source="Indonesia Issue", lon=106.8, lat=-6.2, scene=None),
    dict(n=41, region="S & SE ASIA", field="crime", place="Jakarta",
         headline="Indonesia KPK marks Anti-Corruption Day in 5 provinces",
         detail="Commission holds the 2026 commemoration across provinces.",
         source="Indonesia Issue", lon=106.8, lat=-6.2, scene=None),
]

# Six big numbers, each from a story shown on the page.
STATS = [
    ("52,165", "Bitcoin, US$, down 11.4%"),
    ("$3,768.60", "gold an ounce, up 2.4%"),
    ("5\u20133", "Sindarov leads Gukesh in Geneva"),
    ("A$690m", "NBN fibre upgrade contracts"),
    ("34%", "of Australian workers abused online"),
    ("70%", "of Kenya Grade 11 textbooks unprinted"),
]

# (UTC time, short label) -- must reach the afternoon.
TIMELINE = [
    ("Dawn", "Kim returns home"),
    ("04:30", "RBI decision"),
    ("08:04", "NBN deals \u00b7 AEDT"),
    ("13:00", "Snooker QF York"),
    ("13:30", "US payrolls"),
    ("14:00", "Chess Game 9"),
    ("Today", "ECO closes"),
]

# Items deliberately left out because they belong to another day.
DATE_CHECK = (
    "Left out as other days' news: Jensen Huang's Senate testimony "
    "(Thu 3 Dec) \u00b7 the Turkey quake (Thu 3 Dec) \u00b7 Nepal's flood "
    "toll, 5,366 (Thu 3 Dec) \u00b7 the El Ni\u00f1o warning (Thu 3 Dec) "
    "\u00b7 Ethiopia's Abiy becomes president (Thu 3 Dec) \u00b7 India's "
    "delimitation bills (Thu 3 Dec) \u00b7 the Nobel chair dropped "
    "(Thu 3 Dec) \u00b7 the Kim\u2013Xi summit (1\u20132 Dec; only the "
    "return is Fri 4 Dec) \u00b7 the Europa Clipper flyby (Thu 3 Dec) "
    "\u00b7 US jobless claims, 181k (Thu 3 Dec) \u00b7 the Epstein Senate "
    "bill (Tue 2 Dec) \u00b7 Warren Buffett's death (Tue 2 Dec) \u00b7 "
    "the Mauritania boat (Mon 1 Dec) \u00b7 the Alaska quake (30 Nov) "
    "\u00b7 the Joe Louis pardon (Tue 2 Dec) \u00b7 the Riemann prize "
    "(Tue 2 Dec) \u00b7 the UAE quits the Sudan Quad (Tue 2 Dec) \u00b7 "
    "the Scottish Budget (Thu 3 Dec) \u00b7 Andrew loses the City "
    "Freedom (Thu 3 Dec) \u00b7 the Botswana elephants announced "
    "(2\u20133 Dec) \u00b7 UK abortion data published (Thu 3 Dec) \u00b7 "
    "Gaza items (Thu 3 Dec) \u00b7 the MLB lockout (Tue 2 Dec).")
NOT_YET = (
    "the Fed decision (9 Dec) \u00b7 the Gambia election (Sat 5 Dec) "
    "\u00b7 the Nobel ceremony (10 Dec) \u00b7 the Geminids (13\u201314 Dec) "
    "\u00b7 the Supermoon (23 Dec) \u00b7 the payrolls result (out 13:30 "
    "UTC, after print) \u00b7 Chess Game 10 (rest day) \u00b7 the "
    "India\u2013US trade talks outcome.")

HOW_SURE = [
    ("OFFICIAL", "an authority's own word"),
    ("CONFIRMED", "two or more major outlets"),
    ("REPORTED", "one outlet's reporting"),
    ("CLAIM", "one side's account, unverified"),
]
