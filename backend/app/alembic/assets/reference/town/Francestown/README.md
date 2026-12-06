# Francestown: Research for Ask NH Education Facts

Cited facts and figures for answering Francestown, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 5 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Francestown is one of nine towns in the Contoocook Valley School District (ConVal, SAU 1) until July 1, 2027. The district runs Francestown Elementary School in town (the site lists kindergarten to grade 4); Francestown's students in grades 5–8 mostly attend Great Brook School in Antrim (41 in September 2025, against 4 at South Meadow in Peterborough) and its high school students attend ConVal Regional High School in Peterborough (46) with the Region 14 Applied Technology Center. In March 2026 Francestown's voters withdrew from ConVal (360–106); the State Board of Education chartered the Francestown Independent School District (FISD) in May 2026, which plans to run Francestown Elementary from preschool to grade 5 from July 1, 2027, leave SAU 1 to form its own one-district SAU (a special school district meeting votes on that plan on December 12, 2026), buy the school building, and send its students in grades 6–12 to ConVal and other districts on tuition.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `fisd-governance-staff-and-services.md` | 70 facts in 13 topics and 2 number tables.; One proposed shared topic; Where facts are placed; Search use; Questions answered wholly by earlier files | 13 | 71 | 2 | 6.5 MB |
| `francestown-elementary-and-families.md` | Francestown Elementary's Classes, Combined Grades and Staff; Reading Groups, Challenge and Enrichment at Francestown Elementary; Math, Reading Screening and Plans for Math at Francestown Elementary; Francestown Elementary's Day, Kindergarten and After-School Care; Public Preschool for Francestown's Young Children; Starting Kindergarten at Francestown Elementary: Age, Registration…; Outdoor Lions Learning, Harris Center and Recess at Francestown…; Lunch at Francestown Elementary: Hot Meals, the Kitchen and Local… | 16 | 63 | 4 | 0.3 MB |
| `grades-5-8-and-buses-from-francestown.md` | Where Francestown's 5th to 8th Graders Go Now and Where FISD Plans…; Francestown's Buses, Late Buses and FISD's Plan for Transportation; School Calendars and Weather Days Under Two Systems; Moving to a Larger School: Class Sizes, FISD's Education Committee…; Homeschooled and EFA Students and Middle School Classes After July…; What the December 12 Vote Does and Does Not Decide for Grades 5–8 | 6 | 30 | 3 | 2.2 MB |
| `high-school-tuition-from-francestown.md` | Which High Schools FISD Has Named, Signed With and Left Out; How the Agreements Are Being Negotiated, Approved and Written; Sports and Clubs for Tuition Students; School Sports Rules: Concussions, Medical Coverage and Cooperative…; Region 14 and Other Career Programs for Francestown's High School…; What Families May Pay at ConVal High, and What FISD Has Set; Graduation Requirements and Course Access at ConVal High for Tuition…; Counseling and Mental Health Support at ConVal High; A Voice for Tuition Families… | 9 | 45 | 4 | 16 MB |
| `money-and-fisd-finances.md` | The December 12 vote (warrant read in full); The $100,000; The SAU's cost; Taxes; The building; Special education | 8 | 48 | 6 | 6.1 MB |
| **Total** | | **52** | **257** | **19** | **31 MB** |

`brief.md` is the brief the research agents worked from. 5 agents (Sonnet) used about 2.87 million tokens.

## Checks

- **Parser:** all 5 files pass the backend's parser (`tools/check_mine.sh "Francestown"`): 257 facts, 19 tables, 19 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 47 partial, 12 full, 1 with a written gap and no facts.
- **Topics:** no new topics flagged by the loader.
- **Places:** town Francestown 137, district Contoocook Valley 100, (no place) 6, district Amherst 3, district Mason 3, district Hillsboro-Deering Cooperative 2, sau 1 2, district Cornish 1, district Goffstown 1, district Hill 1, district Souhegan Cooperative 1.
- **Pending facts:** 12 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 5 total 31 MB; each is under 100 MB.
- **Quotes:** 624 of 683 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | The Francestown Withdrawal Study Committee's October 2025 report put the cost of transportation at $156,956, based on Fr… (`grades-5-8-and-buses-from-francestown.md` fact 7) | `raw/middle/study/francestown-withdrawal-study-final-report-2025-10-excerpt.txt`: every figure in the fact found in the saved copy |
  | ConVal's systems administrator told the negotiating teams on August 12, 2026 that Chromebooks are the student devices at… (`fisd-governance-staff-and-services.md` fact 1) | `raw/fisd/negotiations/negotiations-2026-08-12-minutes.txt`: every figure in the fact found in the saved copy |
  | On August 8, 2026 voters at FISD's special district meeting amended Article 2, the operating appropriation, from the $10… (`money-and-fisd-finances.md` fact 10) | `raw/money/fisd/fisd-sau-withdrawal-plan-2026-10-excerpt.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 33 facts have every figure there; 8 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 77 derived facts were skipped.
- **Unmatched figures (main session):** figures of four or more digits that the script could not find in the cited copy were searched for in the town's other raw copies; the ones that stayed unmatched were traced by hand and none was wrong: in `money-and-fisd-finances.md`, the SAU 89 and SAU 103 budget figures ($206,611.78, $221,828.41, $141,775.90, $153,390.53 and $159,771.93; read from the plan's page image, page 31) and 24.49% for ConVal's special education share (the study report's page 57 image). The images are saved in `raw/money/img/`. Percentages and rates under four digits were not checked.

## Premises checked

| Question says | What the sources show |
|---|---|
| "another $100,000 just to set up our own SAU" (P2.2) | Not quite. The $100,000 was the amount on the August 8, 2026 warrant (Article 2; a July 14 hearing notice numbered it Article 3). Voters amended it to $120,000 and passed it. It funds all… |
| "instead of sharing a superintendent with another small town" (P2.2) | The plan compares only SAU 1 and its own SAU. It does not describe buying services from another district's SAU. FISD's committee said in September 2025 that it had investigated contracting… |
| ConVal "is trying to charge" or "plays hardball" on the building (P2.3, P5.1) | No source shows ConVal asking more than the roughly $1.1 million FISD names. The price follows a cost formula in RSA 195:28. FISD wrote in November that prices for the building and… |
| "a town of 1,600 people" (P5.2) | The site's Census estimate (ACS 2020-2024) is 1,398 with a margin of error of 200 (2015-2019: 1,549 plus or minus 191). The 2020 Census count was not retrieved (the Census API needs a key). |
| "just paperwork" or "lock in how much the new administration will cost" (P11.1) | Neither. The only article asks voters to accept the SAU organization under the plan. It appropriates nothing. The plan's costs are estimates; the district budget, SAU budget and bond are… |
| Mason, Hill and Cornish "made small independent districts work" (P16.1) | They differ. Mason left the Mascenic cooperative and SAU 63 in 2009 and bought its school with a $5 million bond. Cornish left SAU 6 on July 1, 2017 and buys central office services from… |
| "$50,000+ for lawyers and consultants just to negotiate with ConVal" (P16.2) | The plan's FY2027 transition budget has legal $55,500 and consulting $32,000, each including the SAU's share. Together they are $87,500 of $120,000 (derived). FISD's board says the legal… |
| roof, septic and heating once the town owns the building (P16.3) | ConVal's 2023 Existing Conditions Assessment covers only the middle and high schools, not Francestown Elementary. ConVal's own worksheet gives the roof as replaced in 2010; its capital… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Peterborough `money-and-governance.md` (`district-sau-governance` 10):** the plan's "$192,260" sentence is read there as savings or cost; the plan's table (printed page 15) shows $192,960 for the five contracted posts and says the district, not the SAU, carries auditing, legal, payroll processing, software, insurance and cybersecurity. Fact 9 there says the ConVal weighting gives Francestown about 8%; the SAU 1…
- **Alstead's `money-and-governance.md` (`substitute-teacher-rules` 1-2), Middleton's `middleton-elementary-support-and-choices.md` (`school-health-services-rules` 1-4), Newbury's `money-and-governance.md` (`teacher-layoff-and-nonrenewal-rules` 1-2; `special-ed-iep-implementation-rules` 1-2):** cited here for the state rules; nothing in them needed correction.
- **Antrim `great-brook-support-and-choices.md`:** `district-attendance-zones-and-transfers` 1 says the sheets don't say which students ride which bus and that no source lists which towns send 5th–8th graders to Great Brook; Francestown's Bus 22 sheet reads "MS only" at its transfer to Bus 23 (here, `district-attendance-zones-and-transfers` 1). `district-transportation` 1 couldn't read the late bus stops; the GBS…
- **Peterborough `south-meadow-support-and-choices.md`:** `district-transportation` 4 says no stop lists were read for the late buses and that "whether Peterborough students ride" one is unstated; the Greenfield/Francestown SMS late bus sheet shows Route 136 and Route 47 stops (here, `district-transportation` 5). Its "Not retrieved" says no source lists which towns' students attend SMS rather than GBS; for…
- **Amherst `amherst-middle-school.md`:** its gap on Algebra I in grade 8 is unchanged (a search on December 5, 2026 and AMS's handbook gave nothing); AMS's calendar, early releases and 8:30–3:24 day are in `district-school-day-and-calendar` 2–3 here.
- **Agent 2 (grades 5–8, buses; `grades-5-8-and-buses-from-francestown.md`):** the FISD board approved the Amherst Middle School agreement for grades 6–8 on October 21, 2026 and the finance committee called it "non-exclusive" (high-school-tuition-options 3–4); the plan puts grade 5 at FES and says FISD will bus students only to "the receiving district attended by the majority of Francestown students"…
- **Agent 4 (money; `money-and-fisd-finances.md`):** ConVal's proposed 2027-28 budget lists $1,200,000 of "Francestown Tuition" revenue (district-tuition-contracts 5); at ConVal's November 14 work session the business administrator said "$1.1M in revenue is lost" and a board member said "we are losing over $800K in State Aid," and the sale price of the school was given as "$1.128M"…
- **Agent 5 (governance, staff and services; `fisd-governance-staff-and-services.md`):** FISD's October 21 minutes say "current ConVal teachers have no automatic right to FISD positions; FISD positions are new and employment is not guaranteed" (P14.1), that FISD's Education Committee began meeting November 2, 2026 and that a Building and Grounds Committee was created November 18; the October 21 action items list a…
- **Temple's `conval-high-and-region-14-from-temple.md` (not yet written when this file was made):** graduation, dropout and attendance figures and the attendance policy, JROTC, job placement and Learn Everywhere are cited from it by file name only (school-programs-after-grade-6 1).
- **Agent 3 (`high-school-tuition-from-francestown.md`):** the tuition agreements' status is in FISD's records, not in my facts. On October 21, 2026 FISD's board approved a tuition agreement with the Amherst School District for Amherst Middle School grades 6-8 (the October 27 committee minutes call it non-exclusive) and an enrollment agreement with Souhegan Cooperative School District for grades 9-12 (an initial…
- **Agent 5 (`fisd-governance-staff-and-services.md`):** FISD's board has hired a retired superintendent as consultant and chair of its Education Committee, formed a Building and Grounds Committee, voted that "current ConVal teachers have no automatic right to FISD positions," is drafting a personnel policy that uses the ConVal contract "as the floor for salary, health insurance, personal days, and PD time," plans a…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.education.nh.gov (4), docs.google.com (3), drive.google.com (3), cvsdtransport.wixsite.com (2), simbli.eboardsolutions.com (2), www.francestownisd.org (1), www.healthykidsprograms.com (1), recruiting.paylocity.com (1), www.fdmealplanner.com (1), my.doe.nh.gov (1), www.revenue.nh.gov (1). Chrome pass, December 5, 2026 (one Sonnet agent for Bennington, Dublin and Francestown): 1 fact added, NH DOE's school lunch application page (a new district must contact the state program team and be fully approved before serving meals). The school district's Drive folders for every month held no minutes beyond what the raw folder already has, and Souhegan's November 23 draft minutes do not mention Francestown's tuition agreement. Still open: the same ConVal items as Bennington.
