# Westmoreland: Research for Ask NH Education Facts

Cited facts and figures for answering Westmoreland, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Westmoreland is a Cheshire County town on the Connecticut River, across from Vermont, with about 2,200 people in the Census estimates. The Westmoreland School District, in SAU 29 (the Keene SAU office, with Keene, Chesterfield, Harrisville, Marlborough, Marlow and Nelson), runs Westmoreland School (kindergarten to grade 8; 125 students in October 2024) and decides its budget at a traditional annual district meeting. Its students in grades 9 to 12 attend Keene High School, with the Cheshire Career Center, on tuition under the Keene AREA agreement (in place since 1966; a new 20-year term from July 1, 2026).

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `day-buses-and-families.md` | Public Preschool Programs Near Westmoreland; Preschool and Child Care Near Westmoreland; Kindergarten Day Length by District; Kindergarten Size at Westmoreland School; Westmoreland School's Day, Pickup, After-School Care and Calendar; Westmoreland School's Buses, River Road and Storm Closings; After-School Care, Youth Sports and Summer Options Around Westmoreland; Westmoreland Public Library Hours and Story Hour; Internet, Devices and Phones at Westmoreland School | 15 | 57 | 4 | 0.4 MB |
| `keene-high-from-westmoreland.md` | Westmoreland's High School Arrangement With Keene High; Vermont Schools Across the River: Admission and Announced Tuition; Westmoreland's Voice in Keene High's Governance; Westmoreland's Buses to Keene High, Late Buses and the Career Center; How Big Keene High Is, and How Many Students Come From Westmoreland; The Move to Keene High and Early College Credit; Agriculture, Heavy Equipment, Welding and Credits at the Career…; What the Career Center's Catalog Names as Costs; What an Education Freedom Account Pays For:… | 12 | 37 | 6 | 1.1 MB |
| `learning-support-and-homeschool-access.md` | Advanced math in grade 4 (P4.1); One class per grade and mixing (P4.2); Tutoring and an IEP (P5.1); Counselor (P5.3); Competency-based grades (P7.1); State math scores (P7.2); Languages, art and music (P7.3); Honors preparation (P9.1); Teams (P9.2) | 10 | 64 | 2 | 1.6 MB |
| `money-and-governance.md` | The budget; Taxes; Keene High and the middle grades; Meetings and voting; Teachers; Enrollment | 9 | 64 | 7 | 4.0 MB |
| **Total** | | **46** | **222** | **19** | **6.9 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.17 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Westmoreland"`): 222 facts, 19 tables, 19 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 39 partial, 21 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Westmoreland 170, town Westmoreland 21, district Keene 11, sau 29 8, (no place) 7, district Cedarcrest School 3, town Keene 2.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 6.9 MB; each is under 100 MB.
- **Quotes:** 566 of 578 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Westmoreland is in Region 5 of New Hampshire's community mental health centers, served by Monadnock Family Services at 6… (`learning-support-and-homeschool-access.md` fact 6) | `raw/programs/community-mental-health-centers.csv`: every figure in the fact found in the saved copy |
  | Keene High's catalog lists 11 Early College courses, all through River Valley Community College (up to two free a year f… (`keene-high-from-westmoreland.md` fact 3) | `raw/keene/khs-ccc-program-of-studies-2026-27.excerpts.txt`: every figure in the fact found in the saved copy |
  | Turnout in Westmoreland's March school elections has been a few hundred voters: 248 of 1,267 registered voters cast ball… (`money-and-governance.md` fact 3) | `raw/money/town-report-2025-school-and-trustee-pages.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 18 facts have every figure there; 10 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 75 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| A "15-kid" eighth grade (P6.1) | Consistent. The site counts 17 Westmoreland residents in grade 8 in 2024-25 and 16 in 2025-26, and 15 in 2019-20 (district-classrooms-and-staff 1; table… |
| A "1,400-student" Keene High (P6.1) | Not one figure. KHS's About page says "approximately 1,400," the site's October 1, 2024 count is 1,280, and its principal told Marlborough's board on October 19, 2026 that the total was… |
| Kids "leave crazy early" on the Keene High bus (P6.2) | Partly. Westmoreland's sheet shows the earliest stop on a bus feeding the Keene High run at 7:08 a.m. on River Road and arrival at Keene High at 8:15, about 67 minutes aboard (**derived**)… |
| "Oak Meadow or Putney" are private schools an EFA can pay (P6.3) | Partly. Oak Meadow, in Putney, Vermont, is a homeschool curriculum company that also enrolls children in a distance learning school, priced per year or per high school course, not a day… |
| The Career Center offers heavy equipment or welding (P8.1) | No. The 2026-27 catalog has no heavy equipment or welding program; the word "weld" doesn't appear in it (cte-center-programs 4). Vermont's Windham Regional Career Center teaches both in… |
| A student can spend "half his day" at the Career Center (P8.1) | Not stated. The catalog says CCC programs are "two full year courses or four semester courses" and gives year-long courses 2 credits, with no minutes a day (cte-center-programs 5). |
| A Westmoreland student could tuition to "Putney" (P12.1) | Putney has no public high school; Putney's public high school students attend Brattleboro Union High School (cross-state-school-tuition-rules 1). |
| "Keene is our only public option" (P12.1) | Keene High is the assigned school; other public schools need an exemption under state law or a family-paid tuition. Brattleboro's district announces $20,000 for 2026-27 against Keene's… |
| Keene High offers dual enrollment "through Keene State" (P12.3) | Mostly through River Valley Community College: all 11 Early College courses on KHS's list are River Valley's; Keene State's route is its Accelerated High School Program and 8 elective… |
| Late buses to clubs and help (P20.2) | None printed on Westmoreland's sheet; the Keene High bus leaves at 3:38 p.m., five minutes after KHS's Advisory or I-Time period ends (district-transportation 3). |
| A bus "straight to the Career Center" (P20.3) | The Career Center is at Keene High's own address, 43 Arch Street, and Westmoreland's sheet lists one destination, Keene High (district-transportation 4). |
| "only about 130 kids in the building" (P3.1) | The school had 125 students on October 1, 2024, 108 on October 1, 2025 and 102 on September 25, 2026 (district report and SAU 29 report). The budget also pays for the 50 residents in… |
| the budget "keeps going up every March" (P3.1) | Up 10.66% for 2025-26 ($4,498,608) and proposed up 2.88% for 2026-27 ($4,628,340); the 2024-25 total ($4,065,219) included a one-time $87,978 reserve transfer (district-budget-and-cost… |
| the K-8 school is "here on Glebe Road" (P3.2) | Right: Westmoreland School is at 40 Glebe Road (town website). No source splits a tax bill between Keene High and the K-8 school; Keene tuition lines were 19.6% of the 2025-26 budget… |
| "small towns ... subsidizing Keene" through SAU 29 (P3.3) | Cannot be settled: no document gives each district's assessment. Westmoreland's line rose 6.23% against 8.7% for all districts, and Keene's share of the increase was 64.5% (derived)… |
| a "default budget" at Town Meeting (P10.1) | The default budget belongs to official ballot (SB2) districts. Westmoreland votes Article 2 at a traditional meeting with a 10% limit over the Budget Committee's figure; the school meeting… |
| the school warrant "takes up most of the tax increase" (P10.1) | True for tax year 2025: the local school rate was 76.6% of the rise in the total rate (derived); not testable for 2026, when the revaluation reset all rates (district-tax-and-state-aid… |
| adequacy aid "dropped again" (P10.2) | Yes: total state aid fell 3.7% in FY2026 and 9.1% in FY2027, and the final FY2027 grant is $22,262 below the estimate the budget used (derived). The drop follows fewer resident students,… |
| a roof, boiler or septic repair coming (P10.3) | None found. The documents read show a $30,000 yearly repair line, painting, no debt, a $232,673 renovation reserve and the Budget Committee's "no major improvements planned"; the school's… |
| "enrollment has been flat" and "a dozen kids per grade" (P13.2) | A dozen per grade is right (108 / 9 = 12.0 in October 2025, derived); flat is not: 140 in 2015, 125 in 2024, 108 in 2025 and 102 in September 2026 (district-consolidation-history fact 2). |
| "has anyone looked at tuitioning middle schoolers to Keene" (P13.2) | No study found in the documents read; Westmoreland is not in Keene's grade 6 or 7-8 AREAs (district-consolidation-history fact 1; district-tuition-contracts fact 6). |
| absentee ballots cover the district vote (P13.3) | The Town Clerk's absentee ballot covers the March election of school officers; the budget is decided at the district meeting by voters present, and the 2026 absentee ballot has no budget… |
| teacher contracts "come up for renewal" (P17.3) | The current four-year contract's cost items run 2024-25 to 2027-28 (approved March 15, 2024); the contract text and end date were not found (district-budget-and-cost fact 9). |
| "we keep losing good teachers" (P17.3) | One year of federal data shows 14 of 15 teachers (93.3%, derived) returning from 2022-23; no turnover rate is published (district-budget-and-cost fact 11). |
| "salaries, health insurance, or Keene tuition" this year (P18.1) | The MS-27 shows functions only: special programs rose $106,943 of a $129,732 net increase; regular programs (with regular Keene tuition) fell $19,252. The 2025-26 lines show Keene tuition,… |
| the School Board or Budget Committee "each month" (P18.2) | The board has five members and meets monthly (second Monday, 5:00 p.m.); the Budget Committee meets a handful of evenings a year; no document gives hours (district-board-and-public-input… |
| enrollment may grow "with all the new folks" (P18.3) | It has shrunk (140 to 108 from 2015 to 2025; 102 in September 2026), with 8 house permits in 2025 and fewer voters on the checklist (town-community-profile facts 1-2). |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Keene High file for Westmoreland (agent 3, `keene-high-from-westmoreland.md`):** Westmoreland's 2026-27 bus sheet carries the Keene High runs, which belong to the Keene High file (P6.2, P20.2, P20.3). Morning: high school students ride an elementary bus to the school and, per the sheet, "Get transfers from W1 & W2" on Bus #3, which leaves Westmoreland School at 7:50 a.m. and reaches Keene High at 8:15 (the stops…
- **Learning and support file (agent 2, `learning-support-and-homeschool-access.md`):** the 2026-27 handbook (raw/day/westmoreland-handbook-2026-27.cleaned.txt) has the middle school's Academic Advisory period (daily; reassessment, interventions with special education and other specialists, help from teachers), Algebra I for eighth graders "particularly inclined toward math or science" (recommended after seventh…
- **Money and governance file (agent 4, `money-and-governance.md`):** SAU 29's October 2026 enrollment chart gives Westmoreland 102 students on October 1, 2026 (town/Marlborough/raw/money/sau29-superintendents-report-2026-10-enrollment-chart.txt: "Westmoreland 102"), against 108 in 2025-26 and 125 in 2024-25 (the site's enrollment data); the handbook says regular school board meetings are "the second Monday of each…
- **Day, buses and families (agent 1, `day-buses-and-families.md`):** the handbook's report-card, conference and PowerSchool text (district-curriculum-and-assessment 4 here) bears on P9.3; the handbook also gives the dismissal and no-supervision-after-2:45 rule, the breakfast and lunch prices and a lunch-study discipline period, and policy IHCA (summer activities) and IF's "year-round learning" line bear on P16.3…
- **Keene High, Career Center and choices (agent 3, `keene-high-from-westmoreland.md`):** SAU 29's September 15, 2025 Keene High "status of students" report to Chesterfield's board says Keene High's competency-based education model will be fully in place across all classes in 2026-27 (Chesterfield raw/middle/minutes/che-school-board-minutes-2025-09-15.txt), which bears on P6.1 and how Westmoreland's five-level scale…
- **Money and governance (agent 4, `money-and-governance.md`):** SAU 29's June 2026 report says the gym was painted last summer and smaller painting projects are planned (raw/learning/sau29/sau29-superintendent-report-2026-06-excerpts.txt); the site's special education aid data (FY2025 total high-cost cost $89,951 and FY2026 $229,908, entitlements $31,096 and $63,415) and staff data (Instruction Support 7.0 FTE in…
- **School day, buses and families agent (`day-buses-and-families.md`, P1.1, P2.1, P4.3, P5.2, P15.3, P16.3):** the 2025-26 budget lines in the 2024 town report (raw/money/town-report-2024-school-pages.txt) show pupil transportation of $223,137 for regular elementary buses, $0 for regular high school buses, $30,000 for special education high school transportation, $5,000 for athletics and $5,500 for field trips;…
- **Learning, support and homeschool access agent (`learning-support-and-homeschool-access.md`, P4.1, P5.3, P7.2, P9.2, P19.1):** the 2025-26 budget shows a speech pathologist's salary and benefits ($30,656) plus $11,617 of contracted speech, purchased OT of $35,000, psychology $21,887, guidance salary and benefits of $125,690 and health services salary and benefits cut from $65,723 to $33,721 (table printed pp.…
- **Keene High, Career Center and choices agent (`keene-high-from-westmoreland.md`, P6.1, P8.3, P12.1):** Keene High's enrollment was 1,216 on May 22, 2026 and 1,166 on September 25, 2026 (SAU 29 superintendent's June and October 2026 reports; raw/money/sau29-superintendents-report-2026-06-excerpts.txt and the October chart copy), against the "1,400" premise; the AREA Joint Boards met May 27, 2026 with a Westmoreland…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: wes.sau29.org (4), www.sau29.org (3), scholars.unh.edu (3), www.keeneschoolsnh.org (1), my.doe.nh.gov (1), docs.google.com (1), westmorelandnh.gov (1), khs.keeneschoolsnh.org (1), www.sau29.org: (1), wsesu.org (1), www.education.nh.gov (1), wes.sau29.org, (1), drive.google.com (1), wplnh.org (1). Chrome pass, December 5, 2026 (one Sonnet agent for Stoddard, Westmoreland, Salisbury, Danbury and Sandwich): 19 facts added and 4 earlier ones corrected. The school's public Drive folders held the board minutes. Added: the school's own 2026-27 calendar, the 2027 meeting dates (hearing February 5, election March 9, district meeting March 12, 7:00 p.m.), board meeting lengths, counselor hours, the February 6, 2026 hearing figures, the $25,895 tuition rate, an unfinished capital plan, Keene High's report to the board and 11 kindergartners (iPlatform). Corrected: grades 6 and 7 are combined in 2026-27; the September 21 minutes record a first sustainability and possible-combination discussion with Chesterfield; and the 2027 meeting date is now posted. Still open: the 2025 annual report (a scholars.unh.edu PDF), the January 12, 2026 minutes, and the Title I, Kindergarten and Events Calendar pages (empty or script-loaded).
