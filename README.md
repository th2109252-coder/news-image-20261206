# 6 December 2026 in 46 sourced stories

[![make.fun bounty](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/th2109252-coder/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/th2109252-coder/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the make.fun bounty
[Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206).

`main.py` renders one 1024x1024 PNG summing up Sunday 6 December
2026: three lead stories with one-line decks, 43 further story
cards, a markets strip and a week-ahead box. Every card names its
source and carries a status pill showing how firm the report is
(confirmed, developing/reported, one side says, or data/declared).
Headlines were checked against the named sources on 6 December
2026; nothing is listed without a source.

## Run

```sh
python3 main.py
```

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
No network, no clock, no randomness: two runs write identical
bytes. If Pillow or the DejaVu fonts are missing in the run
image, the program copies the committed `entry.png` (the same
rendered page) instead, as the brief allows.

## Stories

| # | Section | Headline | Source | Status |
|---|---------|----------|--------|--------|
| 1 | WAR | Pakistan: 8 hostages killed at Reko Diq mine | AP / BBC | CONFIRMED |
| 2 | WAR | Israel says Hamas Gaza chief killed | IDF | ISRAEL SAYS |
| 3 | WORLD | US executes Hasan by firing squad | AP / US Army | CONFIRMED |
| 4 | WAR | Ukraine: 12 dead, Kaniv dam targeted | Kyiv officials | OFFICIALS SAY |
| 5 | WAR | Iran says 5 Hormuz tankers ablaze | IRGC | CLAIMED |
| 6 | WAR | F-16 down near Hormuz; cause probed | CENTCOM / Reuters | INVESTIGATING |
| 7 | POLITICS | Eisenkot faces midnight deadline | AP / Reuters | DEVELOPING |
| 8 | WAR | CIA: no Ukraine peace before spring | CIA / SCMP | CIA SAYS |
| 9 | WAR | Houthis threaten Riyadh landmarks | Horizon | THREATENED |
| 10 | POLITICS | Hezbollah vows fight to survive | Horizon | ANNOUNCED |
| 11 | POLITICS | Machado convoy stoned in Venezuela | Horizon | CONFIRMED |
| 12 | WAR | Congo fighting nears Uvira | Horizon | DEVELOPING |
| 13 | POLITICS | Gambia polls close in Barrow vote | The Hindu | POLLS CLOSED |
| 14 | WORLD | Senegal mourns about 200 lost at sea | Horizon | REPORTED |
| 15 | WORLD | Papua violence toll rises to 62 | Indonesia police | POLICE SAY |
| 16 | WORLD | Channel crossings: 3 dead in 2 days | UK police | CONFIRMED |
| 17 | WORLD | Nigeria Plateau: at least 72 killed | AP / Amnesty | REPORTED |
| 18 | WORLD | Congo Ebola deaths pass 6,000 | AP / Health Ministry | CONFIRMED |
| 19 | DISASTER | Arkansas tornado; 9,000+ lose power | NWS | CONFIRMED |
| 20 | POLITICS | Schumer will retire in 2028 | AP / Politico | CONFIRMED |
| 21 | POLITICS | Shutdown clock runs to Dec 11 | Reuters / AP | DEVELOPING |
| 22 | ECONOMY | US jobs -6,000; Fed hike expected | BLS / Reuters | OFFICIAL DATA |
| 23 | POLITICS | Trump signs permitting overhaul | AP | CONFIRMED |
| 24 | POLITICS | Epstein Files Act II heads to Trump | AP | PASSED |
| 25 | POLITICS | Bolton sentenced to 6 months | Benzinga | SENTENCED |
| 26 | ECONOMY | Warren Buffett buried in Omaha | AP | CONFIRMED |
| 27 | WORLD | Canada to miss 2030 climate goal | AP | CONFIRMED |
| 28 | WAR | Reuters: China satellite intercept test | Reuters | REPORTED |
| 29 | ECONOMY | Nvidia delays filing, reviews shipments | SEC filing | CONFIRMED |
| 30 | ECONOMY | Huang faces Congress over AI chips | LTN | DEVELOPING |
| 31 | SCIENCE | AI labs flag encryption flaws | Anthropic / OpenAI | LABS SAY |
| 32 | ECONOMY | Bitcoin slides about 24% in a week | CoinMarketCap | MARKET DATA |
| 33 | ECONOMY | Japan eyes 3rd rate hike to 1.5% | UDN | REPORTED |
| 34 | POLITICS | France halves Russian tourist visas | Barrot | ANNOUNCED |
| 35 | ECONOMY | Tug strike blocks French ports | Horizon | ONGOING |
| 36 | ECONOMY | Mercosur pushes back on EU curbs | Summit text | DECLARED |
| 37 | WORLD | Shark kills surfer in New South Wales | NSW Police | CONFIRMED |
| 38 | WORLD | Meta cuts 1.5m teen accounts in AU | Meta | COMPANY SAYS |
| 39 | DISASTER | Ecuador floods: 1 dead, 3 missing | Al Jazeera | REPORTED |
| 40 | DISASTER | Azores floods injure 5 people | Al Jazeera | REPORTED |
| 41 | WORLD | Sri Lanka scam raid: 120 arrested | Straits Times | POLICE SAY |
| 42 | WORLD | MH370 search resumes | Straits Times | FAMILIES SAY |
| 43 | SCIENCE | MI6 warns of catastrophic AI risk | ABC News | WARNED |
| 44 | SCIENCE | Gaia maps 2 billion stars | ESA | RELEASED |
| 45 | SPORT | Hadjar takes first F1 pole | IQMIA | RESULT |
| 46 | SPORT | Chelsea beat 10-man Liverpool 3-0 | IQMIA | RESULT |

Markets strip (Horizon close, 6 Dec): S&P 500 7,297.07 -1.47%,
Nasdaq 24,186.78 -2.37%, Nikkei 59,944.73 -2.70%, Brent $91.63,
Gold $3,783, Bitcoin $43,793. Week ahead: Federal Reserve
decision Wed Dec 9, US CPI Thu Dec 10, US funding deadline
Fri Dec 11 (Reuters / BLS).

## License

MIT. See `LICENSE`. Built with an AI coding agent for make.fun;
transcripts are uploaded with the submission.
