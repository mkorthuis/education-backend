# Canterbury: Research for Ask NH Education Facts

Cited facts and figures for answering Canterbury, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Canterbury's students attend Canterbury Elementary School (CES, in town; about 90 students) in the Shaker Regional School District (SAU 80), then Belmont Middle School and Belmont High School in Belmont, with career programs at the Huot Technical Center in Laconia, the Winnisquam Career Center or the Concord Regional Technical Center (check which).

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `belmont-high-and-career-programs-from-canterbury.md` | Career Centers Open to Belmont High Students, and What They Take…; Phones and Quiet Spaces at Belmont High; Habits of Work at Belmont High; Belmont High's School Day and the 7:10 Question; Canterbury's Buses to Belmont High and the Late Bus; AP and Honors Courses at Belmont High; NHTI Early College and What Belmont High Says About Planning for…; How Belmont High Prepares for Work After Graduation; Youth Service and Mentoring Around Canterbury and Belmont High | 11 | 26 | 4 | 4.2 MB |
| `canterbury-elementary-and-families.md` | Canterbury Elementary's Day, Drop-Off, Care and Closings; Canterbury Elementary's Classes, Teachers and Enrollment; Registering for Kindergarten at Canterbury Elementary; Canterbury's Buses, Roads, Pickup Changes and Storm Closings; Lunch, Free and Reduced-Price Meals and Unpaid Balances at…; Field Trip Costs for Canterbury Elementary Families; The District's Field Trip Bus Line; Preschool for Canterbury Children; Child Care and Preschool in Canterbury | 17 | 83 | 3 | 5.3 MB |
| `canterbury-support-and-belmont-middle.md` | Moving From Canterbury Elementary to Belmont Middle School; Class Sizes at Belmont Middle School and Canterbury Elementary; Special Education, Speech, OT, 504 Plans and Reading Help at…; Reading Programs and Test Results at Canterbury Elementary and the…; How Canterbury Elementary, Belmont Middle and Belmont High Compare; Gifted Students, Enrichment, World Languages, Band and Sports at…; Using Canterbury Elementary's and Belmont's Programs From Home…; Education Freedom Accounts in Canterbury; Counseling at… | 13 | 52 | 0 | 11 MB |
| `money-and-governance.md` | Tax bill (P4.1); Cost split (P4.2); Default budget (P4.3); Special education money (P5.3); Closing CES (P10.1); Budget in plain English, cost per pupil, salaries and insurance (P11.1-P11.3); Turnover, technology fund, HVAC, buses, board seats (P13.3, P15.2, P20.1-P20.3); Concord or a charter school (P3.3) | 11 | 67 | 3 | 60 MB |
| **Total** | | **52** | **228** | **10** | **81 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.25 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Canterbury"`): 228 facts, 10 tables, 10 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 32 partial, 28 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Shaker Regional 191, town Canterbury 27, (no place) 2, district Concord 2, town Concord 2, town Tilton 1.
- **Pending facts:** 9 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 81 MB; each is under 100 MB.
- **Quotes:** 471 of 533 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | A family can apply for free or reduced-price meals for a Canterbury Elementary student at any time in the school year, w… (`canterbury-elementary-and-families.md` fact 2) | `raw/elementary/ces-handbook-2026-27.txt`: every figure in the fact found in the saved copy |
  | Tilton School lists 2026-27 day tuition of $47,000 and seven-day boarding of $75,200, says it will run day-student bus r… (`belmont-high-and-career-programs-from-canterbury.md` fact 2) | `raw/high/pages/tilton-school-tuition-2026-11-29.txt`: every figure in the fact found in the saved copy |
  | Parents can check a Canterbury Elementary child's meal balance at any time by calling the SAU office (603-267-9223 ext.… (`canterbury-elementary-and-families.md` fact 3) | `raw/elementary/ces-handbook-2026-27.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 15 facts have every figure there; 24 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 59 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| Kindergarten at CES is full-day or half-day (P1.1) | Not stated anywhere checked. CES gives one school day for all grades, 8:30 a.m. to 3:10 p.m., with drop-off supervision from 8:10 (district-school-day-and-calendar 1–3). |
| Before-school care at CES (P1.2) | None run by the school or district. The Canterbury Whole Child Center in the Parish House (7 a.m. to 6 p.m., ages 2.5 to 12) is the local option, and the district bus sheet has a stop at… |
| CES has "around 90" students (P2.1) | The site's data show 90 in 2024-25. The district counted 111 in K–4 in 2025-26 and 128 in K–5 on October 1, 2026 (district-classrooms-and-staff 1). |
| Grades may be combined into split classrooms (P2.1) | Not now: the 2026-27 staff list has two kindergarten, two grade 1 and one teacher each for grades 2 to 5. In 2019-20 CES did use combined classrooms (K-1, 1-2 and 3-4-5)… |
| "Pickup at the end of our driveway" (P2.3) | The sheet lists stops at a house number (81 of 107 morning stops) or a road intersection (26); it doesn't say how far from a driveway (district-transportation 3). |
| A morning ride from Baptist Road to Belmont Middle (P2.3) | Scheduled 30 to 44 minutes (6:41 to 6:55 a.m. stops, Belmont Middle at 7:25), by the sheet's times (district-transportation 2). |
| Buses on dirt roads near Kimball Pond; kids walk to the paved road (P10.2) | Kimball Pond Road has two stops each on one morning and one afternoon trip, and side roads have turnarounds; no source says which roads are dirt or that children are told to walk to a… |
| Public preschool in town (P10.3) | None at CES; the district's preschool is at Belmont Elementary (25 pre-K students on October 1, 2026, none at CES) (district-preschool 1). |
| Homework Club and Newspaper Club are after-school clubs (P12.1) | Homework Club is (Mondays and Wednesdays, 3:15 to 4:15). Newspaper Club meets before school, Mondays 8:00 to 8:30 a.m. No club meets every day (district-enrichment-and-advanced-learners… |
| A bus to a grandmother's in Boscawen (P12.3) | The handbook allows a different stop only on a parent's written request and the principal's approval; no source says whether a stop outside the district is possible… |
| Three children on two schedules, far-apart pickups (P14.1) | On the same road the middle school pick-up and the elementary pick-up are usually 75 to 94 minutes apart, and as little as 44 (district-transportation 7; table… |
| A winter skating program (P14.3) | Not found in the handbook, calendar, newsletters, board minutes or town newsletter. The calendar lists other trips; the district's field trip bus line fell $2,000 in the 2026-27 request… |
| CES partners with Shaker Village (P15.1) | No agreement is named. CES's long-running partner is the Canterbury Historical Society (the one-room schoolhouse program, a 2026-27 "Time Travel" theme and a Tricentennial committee); the… |
| Volunteers pay for their own background check (P15.3) | They do not: the district pays the fingerprinting and records check fees, except for contracted providers (district-volunteers-and-partners 2). |
| Overdue lunch balances (P18.2) | Policy EFDA lets the district extend credit for meals, calls weekly, then nightly at $10, never denies K–2 snack milk, and may use a collection agency; the district covers bad debt when a… |
| Early release (P9.2) | The 2026-27 calendar lists one, the last day of school, June 16, 2027 (district-school-day-and-calendar 8). |
| The school part of the tax bill "jumped again" (P4.1) | Partly. The school rate rose 23.8% in 2024 and fell 6.0% in 2025; for 2026 the town's total rate fell 23.0% ($20.49 to $15.78), but the town's two sample homes' bills rose 13.88% and… |
| CES has "about 90 kids" (P4.1) | The site's 2024-25 count (grades K-4) is 90; the district counted 111 in October 2025 (K-4) and 128 in October 2026 (K-5). The tax is Canterbury's share of the whole district's cost, not a… |
| A default budget at "the March meeting" (P4.3) | Shaker votes by official ballot: the deliberative session is Thursday, February 4, 2027 at Belmont High, and ballots are March 9, 2027. The default can be higher than the proposal… |
| A Special Education Expendable Trust Fund (P5.3) | Correct: created 2003, balance $396,763 in early 2026, up to $50,000 added March 2026 (971 to 374). |
| Enrollment "around 90" could lead to closing or consolidating CES (P10.1) | No proposal found; enrollment is 128 (K-5); BES has "no empty classrooms"; state law since October 8, 2026 requires a vote of the voters in the municipalities served. |
| A "$28M+" budget (P11.1) | The 2026-27 sub-total general fund is $28,796,829; the budget article voters passed was $30,546,829. |
| Cost per pupil "around $23,000" (P11.2) | Right: $23,031 in the site's 2024-25 data; the 2026 warrant prints $22,612.51. No figure exists for CES alone. |
| A "School Technology Expendable Trust Fund" and Chromebooks (P15.2) | The fund exists (created 2010, about $152,013 before a $20,000 addition) but its plan lists network and classroom equipment, not Chromebooks, which the district leases. |
| HVAC replacement and a "big bond soon" (P20.1) | HVAC work was finished at CES in summer 2026 and more is needed districtwide, but no bond has been proposed and the district has no bonded debt. |
| Trouble hiring bus drivers and substitutes (P20.2) | No district document describes a bus driver shortage; a part-time CES physical education post was covered by substitutes "due to the lack of applicants" and unfilled special education jobs… |
| "One or two reps" on the Shaker board (P20.3) | Three of the seven seats are Canterbury's, and the chair is a Canterbury member; a Canterbury member is moving away and the seat will stay empty until March 2027. |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Belmont file (`belmont-high-and-huot.md`):** school-programs-after-grade-6 7 says BHS reported no dual enrollment students to the federal 2023-24 collection, while the district's needs assessment says 14% of BHS students took dual enrollment in 2023-24 (district-enrichment-and-advanced-learners 4 here); the two aren't reconciled. The same file's cte-center-programs 4 and the Albany file's…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.sau80.org (5), ces.sau80.org (2), www.nhiaa.org (1), thecrtc.org (1), www.nhti.edu (1), winnie.com (1), ftp.granit.unh.edu (1), www.education.nh.gov (1), education.nh.gov (1), www.ed.gov (1), bms.sau80.org (1), www.revenue.nh.gov (1), www.schoolspring.com (1). Not yet opened in a browser.
