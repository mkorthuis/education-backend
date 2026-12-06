# Woodstock: Research for Ask NH Education Facts

Cited facts and figures for answering Woodstock, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Woodstock's students attend the Lincoln-Woodstock Cooperative School District (SAU 68, called Lin-Wood), shared with Lincoln: Lin-Wood Public School's elementary (kindergarten to grade 5), middle (grades 6–8) and high (grades 9–12) schools at 72 Linwood Drive in Lincoln. Woodstock has no school of its own in the site's data; one question asks about the old Woodstock Elementary building.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `getting-to-lin-wood-and-the-school-day.md` | Woodstock's Roads, Distances to Lin-Wood and the Career Centers, and…; Who Maintains Woodstock's Roads; Woodstock's Emergency Alerts and the Numbers for Lin-Wood; Lin-Wood's Counselor, Nurse, Psychologist and Social Worker Time, by…; Lin-Wood's Police Officer Time, by School; Ski Racing at Lin-Wood; The Kanc Ski Area and Youth Sports in Woodstock's Town Report; How Many Students Join Lin-Wood at Grade 9 | 8 | 22 | 4 | 0.8 MB |
| `money-and-governance.md` | The 2025 revaluation.; Woodstock's side of the 65/35 split.; Where voters vote.; Lunch.; Other findings. | 11 | 38 | 9 | 5.2 MB |
| `older-students-adults-and-community.md` | The Moosilauke Public Library and Nearby Libraries for Teens and…; Free Online Tutoring for New Hampshire Students; How Big Lin-Wood High Is; Lin-Wood's College-Level Biology and Science ELO; Lin-Wood's STEM/Robotics, Bits and Bytes and Vex Robotics; Career Centers Named in Woodstock's 2025 Community Profile; Adult Learning, Retraining Money and Apprenticeship Hubs Near…; Getting Transcripts and College Credit to White Mountains Community…; What UNH and Plymouth State Ask of First-Year Applicants | 12 | 39 | 3 | 4.4 MB |
| `young-children-and-families.md` | Lin-Wood's website; The old school building; Waitlists and the after-school program | 10 | 28 | 4 | 0.2 MB |
| **Total** | | **41** | **127** | **20** | **10 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.13 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Woodstock"`): 127 facts, 20 tables, 20 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 46 partial, 12 full, 2 with a written gap and no facts.
- **Topics:** no new topics flagged by the loader.
- **Places:** town Woodstock 72, district Lincoln-Woodstock Cooperative 39, (no place) 16.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 10 MB; each is under 100 MB.
- **Quotes:** 282 of 301 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | The Moosilauke Public Library gives library cards free to residents, property owners and employees of Woodstock and Linc… (`older-students-adults-and-community.md` fact 2) | `raw/older/woodstock-library-faq-2026-12-05.txt`: every figure in the fact found in the saved copy |
  | Woodstock's town funds for a community building go to a Community Center Capital Reserve Fund: voters appropriated $50,0… (`young-children-and-families.md` fact 2) | `raw/families/woodstock-2025-town-report-excerpts.txt`: every figure in the fact found in the saved copy |
  | Woodstock's Tax Collector page explains that bills are issued twice a year, the first in June at 50% of the previous yea… (`money-and-governance.md` fact 9) | `raw/money/town-pages/woodstock-property-taxes-page-2026-12-05.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 31 facts have every figure there; 3 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 48 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| Woodstock's school tax rate is "so much higher" than Lincoln's for "the exact same building" (P4.1) | Partly. The local school rate is higher ($4.24 against $2.84 in 2025; equalized $4.11 against $1.81) but Woodstock's total rate is lower ($12.37 against $12.66). Woodstock's own rate was… |
| Enrollment has dropped but the budget keeps rising every March (P4.2) | Yes in the sources: Woodstock's resident students fell 32.2% from 2013-14 to 2025-26, its share of the cost rose 26.5% from 2019 to 2025 while its students fell 18.7% (dbc 1; cp 3). The… |
| The split is 65/35 (Lincoln/Woodstock) and is due another look (P4.3) | The 65/35 split is correct (LM district-tax-and-state-aid 1, 2). From Woodstock's side the share paid has been fixed near 35% while its share of students has been 50% to 56% and of… |
| Other towns nearby cover school lunches (P8.1) | Not supported. FRAC's 2024-25 list shows 0 Lin-Wood and 0 neighboring schools using free meals for all, and only 3 schools in the state; nearby schools charge $3.35 to $3.60 for lunch and… |
| The "elementary building" may need a big bond for a roof or boiler (P8.3) | No bond is on the district's 2026 warrant (LD district-facilities-and-capital 8). There is no Woodstock elementary building in use; Lin-Wood's elementary school is in Lincoln and opened in… |
| Scholarship money comes from "town funds" (P10.3) | Woodstock's town funds list (27 accounts, $2,882,421.59) has no scholarship fund and the town's payments and warrant have no scholarship line; the scholarships found are the Chamber of… |
| A "$10 million-plus" school budget seen "line by line before Town Meeting" (P12.1) | The 2026-27 operating budget is $10,346,163 (LM district-budget-and-cost 1). It is voted at the Lin-Wood district meeting (March 17, 2026), not at Woodstock's Town Meeting (March 10,… |
| The school board could share services with Campton or Thornton (P12.3) | Lin-Wood is its own one-district SAU (68); Campton and Thornton are in SAU 48. No school service shared with either was found. Woodstock does share services with Lincoln (gov 4, 5). |
| Woodstock families use EFAs (P13.2) | A few: 10, 6 and 4 students in NH DOE's counts for 2024-25 to 2026-27 and 3 eligible in the administrator's November 2026 feed (so 1). |
| Fewer families with young children are moving in (P17.2) | Woodstock's resident students and kindergartners have fallen (cp 3), but the Census margins are wide and OPD projects a growing population (cp 1, 2, 4). No source says why families come or… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Lincoln's file `lin-wood-elementary-and-families.md`:** (1) district-classrooms-and-staff 3 says no grade-by-grade enrollment for 2025-26 is in the school table; the resident-student counts add to the elementary school's 97 as kindergarten 12, grade 1 10, grade 2 18, grade 3 17, grade 4 21 and grade 5 19 (this file, district-classrooms-and-staff 1). (2) town-recreation-and-summer 2 gives the Community Center open…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.lin-wood.org (24), www.nh.gov (3), nhes.nh.gov (3), www.education.nh.gov (2), scholars.unh.edu (2), content.myconnectsuite.com (1), www.nhiaa.org (1), www.dot.nh.gov (1), lincolnwoodstockcoop.schoolinsites.com (1), www.loonmtn.com (1), www.aarp.org (1), studentaid.gov (1), sites.google.com (1), www.lin-wood.org** (1). Chrome pass, December 5, 2026 (one Sonnet agent for Lincoln, Woodstock, Lisbon and Milan): 7 facts added (5 in the getting-to-school and money files, 2 in the older-students file). Woodstock's notes and coverage rows cite Lincoln's new Lin-Wood facts (day, elementary, middle and high school, support, money) instead of repeating them. NH DOT's winter policy PDFs (P8.2) and NH DOE's CEP lists are PDFs Chrome cannot read.
