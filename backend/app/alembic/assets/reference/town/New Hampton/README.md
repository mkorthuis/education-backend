# New Hampton: Research for Ask NH Education Facts

Cited facts and figures for answering New Hampton, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. New Hampton's students attend Newfound Elementary School at New Hampton (the questions call it New Hampton Community School; preschool to grade 4), then Newfound Memorial Middle School in Bristol (grades 5–8) and Newfound Regional High School in Bristol (grades 9–12) in the Newfound Area School District (SAU 4), now four towns after Bridgewater, Hebron and Groton left; the private New Hampton School is in town.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `money-and-governance.md` | New Hampton's share rose about 3.8 points, and its first-year bill about 8%.; New Hampton has two of the five Newfound board seats, not one.; No school is proposed for closing in New Hampton, and the rules changed on October 8, 2026.; A plain-English reading of the budget.; Teacher pay is the measured gap. | 12 | 48 | 6 | 2.2 MB |
| `new-hampton-curriculum-support-and-newfound-middle.md` | Grade 5's Move, New Hampton's Classes and the Fifth-Grade Wing at NMMS; Counselors at NMMS Now That Grade 5 Has Joined; Locker Locks and Phones at NMMS; The Special Education Preschool, IEPs Between Schools and Evaluations; Where Home Education and EFA Families Send Information; Where and When NMMS Teams Practice; The Bus Ride Between New Hampton and NMMS, and the Late Bus; The New Hampton School's State Test Results; The New Hampton School's Math and Reading Practices | 12 | 38 | 4 | 40 MB |
| `new-hampton-elementary-and-families.md` | Public Preschool Programs by District; Child Care and Preschool Near a Town; Kindergarten Registration by District; School Hours, Care, Calendar and Absences; School Buses, Routes and Storm Closings; Roads, Sidewalks and Safe Routes Near Schools; School Meals, Prices and Applications; Free and Reduced-Price School Meals: Who Qualifies; How Schools Reach Families | 15 | 39 | 4 | 12 MB |
| `newfound-high-and-new-hampton-school-from-new-hampton.md` | Newfound's Career Centers and How a Class Fits the School Day; From New Hampton to Newfound High, the Career Centers and Colleges; Recovery, Algebra, AP, College Courses, Private School Applications…; Tutoring, Who to Call and How to Complain; Progress Reports and Calls Home; Taking One or Two Classes at Newfound Regional High; Special Education Services for Private School Students in New Hampton; New Hampton School as a Day-Student Option; Where Graduates Go, New Hampton School and Newfound | 9 | 28 | 3 | 2.2 MB |
| **Total** | | **48** | **153** | **17** | **57 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.16 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "New Hampton"`): 153 facts, 17 tables, 17 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 34 partial, 24 full, 1 data only, 1 with a written gap and no facts.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Newfound Area 108, town New Hampton 33, sau 4 2, (no place) 1.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 57 MB; each is under 100 MB.
- **Quotes:** 400 of 451 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | The New Hampton school's office and phone hours are 6:45 a.m. to 3:15 p.m. during the school year, messages left outside… (`new-hampton-elementary-and-families.md` fact 2) | `raw/elementary/news/nhcs-newsletter-2026-09-04.txt`: every figure in the fact found in the saved copy |
  | When Newfound's 2026-27 budget failed, its March 16, 2026 slide put the amount still to cut at $1,250,170.27 and listed… (`money-and-governance.md` fact 1) | `raw/money/newfound/newfound-budget-presentation-2026-03-16.txt`: every figure in the fact found in the saved copy |
  | As of November 29, 2026 the Tapply-Thompson Community Center's summer camp page, which also names New Hampton among its… (`new-hampton-elementary-and-families.md` fact 4) | `raw/elementary/pages/ttcc-summer-camp.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 22 facts have every figure there; 0 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 56 derived facts were skipped.
- **Done in review:** Alexandria's table `nrhs_math_courses_2026_27` listed one-semester algebra, geometry and statistics courses as year-long; the catalog says SEM, 18 weeks, 90 days, and the table is corrected.

## Premises checked

| Question says | What the sources show |
|---|---|
| Bridgewater, Hebron and Groton pulled out of Newfound (P3.1) | Right. They left on June 30, 2025 and formed the Pasquaney district on July 1, 2025 (Alexandria's file, district-consolidation-history 1). New Hampton's local education tax rose 8.1% in… |
| "Over $22,000 a kid" (P3.2) | Right for the state's measure: the site shows Newfound's FY2025 cost per pupil as $22,721 (elementary $24,542) against $22,699 for the state. That measure leaves out tuition and… |
| The budget goes up every March even with a tax cap (P3.2) | Partly. The 2% cap limits the increase in the local assessment only; aid, tuition and other revenue are outside it (Bristol's district-tax-and-state-aid 10, 12). The budget failed in March… |
| Paying to heat half-empty buildings (P3.3) | Not testable. No source gives a building's capacity or floor area. Enrollment at New Hampton Community School fell from 128 (2015-16) to 93 (2024-25), and its budgeted heating oil, propane… |
| The Budget Committee will cut sports and clubs again (P9.1) | Not shown. Sports cuts appeared in the board's cut lists in 2026 and the board chose to close Danbury Elementary instead; the first 2027-28 draft (November 9, 2026) names special… |
| Could the board consolidate New Hampton Community School into Bristol next? (P14.1) | Not proposed in any source. The board's long-range idea (January 2026) was a regional elementary school at the middle school, and New Hampton speakers raised concerns about it; spending on… |
| Staying in SAU #4 (P15.3) | SAU 4 and the cooperative district are different things. A town that withdraws from a cooperative stays in its SAU unless it also completes the separate SAU withdrawal process (library… |
| "Town Meeting" (P20.2) | The Newfound school budget is not on the town meeting warrant. It is decided at the district's own two-session meeting (deliberative session January 31, ballot March 10 in 2026), and New… |
| Bristol outvotes New Hampton (P20.3) | Not as a block. Seats are elected at large; New Hampton holds two of five board seats and Bristol one; in 2026 New Hampton cast more ballots (516) than Bristol (456) on the budget… |
| The Town's Newfound page says "seven-member school board" and names Paul Hoiriis (Town site) | Out of date: the board has had five members since the March 2025 vote, and Dr. Brian Connelly took over as superintendent in July 2026 (Bristol's district-sau-governance 3). |
| The school has either a regular pre-K for everyone or a preschool only for children with special needs (P1.1) | The program is the district's "Special Education Preschool", housed at New Hampton. The Board was told on November 9, 2026 that it "focuses on special education as required, however, per… |
| A kindergartner gets out at 2:00 (P1.2) | Right: the handbook gives 7:30 a.m. to 2:00 p.m., with early release at noon and no separate kindergarten hours (district-school-day-and-calendar 1). There is no after-school program at… |
| Registration paperwork has a deadline tied to screening (P1.3) | No date is posted for registration or for "Kindergarten Connections" events; policy JFAA asks families to register "before opening day or as soon as possible" and lists the papers to bring… |
| Remote days mean kids log on (P4.3) | For kindergarten to grade 4 they don't: the Inclement Weather Plan gives paper-and-pencil work in a bag sent home ahead of snow days, and the district may instead call a traditional snow… |
| There is an earliest drop-off time (P5.1) | Yes: the handbook says parents may drop off from 7:00 to 7:30 a.m. in the car loop, and the school's newsletter says students go out for morning recess from 7:00 to 7:25… |
| Someone reviews forms quickly (P5.3) | No processing time is posted by the district. Federal rule says within 10 operating days of receiving the application (school-meals-eligibility 1; district-meals 1-2). |
| Paperwork shows a guardian can sign permission slips (P12.1) | The handbook asks for the court order where there is a guardianship issue and for other instructions in writing; the district names no document for a relative without a court order… |
| The bus stops at the driveway (P12.2) | The sheets list home stops by house number on most roads and by intersection on others, but policy puts stops "at convenient intervals" and lets drivers load only at authorized stops… |
| An online portal requires a home computer (P12.3) | The Campus Parent app works on a phone, but activation needs an email address; the school also sends progress reports home on paper three times a year (Bristol… |
| A Bristol-side address might choose either school (P14.2) | Assignment is by town: New Hampton families go to the New Hampton school; a written request by July 1 under policy JCA is the way to ask for the other, and nothing says whether a bus would… |
| Class sizes could be 15 or 25 (P14.3) | Each grade from kindergarten to grade 4 is one class; the latest grade counts (October 2024) ran from 8 to 20 (district-classrooms-and-staff 1; table… |
| The bus may not come up dirt roads in mud season (P15.2) | Nothing found says so either way. 43% of the town's maintained roads are dirt (town-streets-and-safe-routes 1) and district policy is silent on mud (district-transportation 6). |
| Volunteering needs background checks (P17.3) | Yes for volunteers with regular contact or one-on-one time with students (Bristol district-volunteers-and-partners 1-11; district-volunteers-and-partners 1-2 here). |
| The school starts at 7:30 and lets out at 2:00 (P19.1) | Right (district-school-day-and-calendar 1). No source gives the reason; the district's September 3, 2026 Transportation Committee notes and the buses' order show that the same four buses… |
| There is a summer camp or reading program in town (P19.2) | Yes: the Gordon-Nash Library's 2026 Summer Reading Program and weekly drop-ins, and a New Hampton School basketball camp for ages 8 to 15; the TTCC camp is in Bristol… |
| A two-hour delay moves the bus time (P19.3) | The delayed opening is 9:30 a.m., two hours after the 7:30 start, but no bus times for a delay are posted (district-transportation 5). |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Alexandria `newfound-high-and-huot-from-alexandria.md`, table nrhs_math_courses_2026_27:** its Length column shows "year" for Integrated Algebra B and C, Algebra I, Honors Algebra I, Geometry, Honors Geometry, Algebra II, Honors Algebra II and Statistics and Probability, but the catalog's Length, Weeks and Days columns for those one-credit courses say "1 Semester," 18 weeks and 90 days; only Integrated Algebra A…
- **Bristol `newfound-high-and-huot.md`, district-homeschool-access 1:** it describes policy IHBG (2023 version: transportation not provided, a request more than 2 days after class starts granted only if there is space). Policy JJJ and its regulation JJJ-R, adopted September 8, 2026 and described in Bristol's middle-school file (district-homeschool-access 1-3), say transportation is provided only within the ordinary…
- **Bristol `newfound-high-and-huot.md`, school-programs-after-grade-6 7 and Alexandria's For another file:** the handbook's AP subject list (it adds Macroeconomics, Microeconomics and Spanish), the profile's, the catalog's and the 2024-25 program of studies' still differ; the catalog marks none as online (school-programs-after-grade-6 5 here).
- **Campton `campton-elementary-support-and-choices.md`, town-school-options-nearby 4:** its New Hampton School application facts are confirmed; this file adds the March 10 notification, April 10 enrollment, rolling admissions and the three-year testing rule for Academic Support Program applicants (town-school-options-nearby 6). Campton places New Hampton School's facts at `district New Hampton School`; this brief…
- **Jackson `community-and-families.md` and Sanbornton `winnisquam-high-from-sanbornton.md`:** their $46,350 day tuition matches the page read here; the school's 2026-27 profile gives 310 students and 47% receiving aid, while the federal survey in the site's data gives 315 (2024).

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.newhamptonnh.gov (4), www.revenue.nh.gov (2), www.education.nh.gov (2), nhcs.sau4.org (2), scholars.unh.edu (1), docs.google.com (1), newhamptonnh.gov (1), www.sau4.org (1), gordonnashlibrary.org (1), projects.propublica.org (1), vlacs.org (1), nrhs.sau4.org (1). 

**Browser pass, November 29, 2026 (Chrome):** read Newfound's Canva fact sheet and Google Slides summary of cuts (a district-wide teacher turnover rate of about 16%, district-classrooms-and-staff 3, which corrects fact 2; New Hampton's $0.64 per $1,000 estimate, district-tax-and-state-aid 8; district-budget-and-cost 5 and 6), the Laconia Daily Sun's reports on the 2024 late rates and New Hampton's line of credit (district-tax-and-state-aid 9), NH DOE's Home Education page (district-homeschool-access 4), the NMMS winter registration page and Midstep brochure (school-programs-after-grade-6 3), the Gordon-Nash Library pages and NH Employment Security's community profile (town-community-profile 1, a new topic section). Not readable: newhamptonnh.gov's document lists (they render empty in Chrome), the DRA's village rate and apportionment PDFs (Access Denied), the UNH town report and ProPublica 990 (PDFs), the NRHS handbook Google Doc (deleted), NRHS's ELO page (empty). Details are in each file's "Not retrieved" bullets.
