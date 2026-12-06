# Greenfield: Research for Ask NH Education Facts

Cited facts and figures for answering Greenfield, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Greenfield is one of nine towns in the Contoocook Valley School District (ConVal, SAU 1). The district runs Greenfield Elementary School in town (preschool to grade 4, with First Friends preschool), South Meadow School in Peterborough (grades 5–8, where Greenfield's older students go) and ConVal Regional High School in Peterborough (grades 9–12) with the Region 14 Applied Technology Center.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `conval-high-and-choices-from-greenfield.md` | The School Resource Officer, Cameras, Visitors and Drills at ConVal…; Greenfield's Police Department and Patrols at the School; Greenfield Students at ConVal High, Public Safety Preparation and…; ConVal High Beside Milford High and Conant High, and the Counts…; Heavy Equipment, and the Distances From Greenfield to ConVal High…; A Commercial License, Electrical Hours and Equipment Training Near…; What New Hampshire Requires to Become a Police Officer; VLACS, New Hampshire's Online Public Charter School; Full-Time… | 11 | 27 | 6 | 0.3 MB |
| `greenfield-elementary-and-families.md` | First Friends Preschool at Greenfield Elementary; Child Care and Preschool Near Greenfield; Greenfield Elementary's Day and Care Before and After School; Greenfield Recreation; Stephenson Memorial Library's Programs for Children; Class Sizes, Grades and Staff at Greenfield Elementary; Greenfield Elementary's State Test Results; Reading, Phonics and Tests at Greenfield Elementary; Speech, Therapy, IEP Follow-Through and Summer Services at… | 13 | 73 | 8 | 0.9 MB |
| `money-and-governance.md` | The tax; What drives next year; Greenfield Elementary; Francestown leaving; Empty seats; Cost per pupil | 8 | 35 | 8 | 21 MB |
| `south-meadow-and-buses-from-greenfield.md` | Greenfield's Buses, Rides, the Late Bus, Weather Days and Charter…; How Greenfield Plows and Who Plows Forest Road; Bullying on the Greenfield Buses and at South Meadow; Paraprofessionals and Specialists at South Meadow; Counselors, Welcoming Families and Who Attends; Greenfield's Residents by Race and Hispanic Origin; Extra Help in Reading at South Meadow; PowerSchool, Grades and Reaching South Meadow's Teachers; Phones at Greenfield Elementary, South Meadow and ConVal High | 11 | 44 | 2 | 0.8 MB |
| **Total** | | **43** | **179** | **24** | **23 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.63 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Greenfield"`): 179 facts, 24 tables, 24 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 36 partial, 24 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Contoocook Valley 138, town Greenfield 34, (no place) 7.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 23 MB; each is under 100 MB.
- **Quotes:** 455 of 493 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | In fall 2023, ConVal's consultant observed 7 occupied classrooms at Greenfield Elementary and saw students using technol… (`greenfield-elementary-and-families.md` fact 4) | `raw/elementary/prismatic/prismatic-ch2-excerpts.txt`: every figure in the fact found in the saved copy |
  | Greenfield is in the service area of Rise for baby and family, the Birth to 3 early supports program (Family Centered Ea… (`greenfield-elementary-and-families.md` fact 4) | `raw/programs/fcess-programs.csv`: every figure in the fact found in the saved copy |
  | Greenfield's board member wrote in December 2026 that ConVal is projecting a reduction of more than $800,000 in state ad… (`money-and-governance.md` fact 5) | `raw/money/town/greenfield-spirit-2026-12-page3-conval-update.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 28 facts have every figure there; 3 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 78 derived facts were skipped.
- **Unmatched figures (main session):** figures of four or more digits that the script could not find in the cited copy were searched for in the town's other raw copies; the ones that stayed unmatched were traced by hand and none was wrong: $908,000 in `money-and-governance.md` (the November 17 minutes print "$908K"). Percentages and rates under four digits were not checked.

## Premises checked

| Question says | What the sources show |
|---|---|
| The school tax portion "jumped again" while elementary enrollment keeps dropping (P2.3) | Partly. Greenfield's local school rate fell from $18.62 (2023) to $12.06 (2024) to $11.01 (2025) and its school tax dollars rose 16.4% in the 2024 revaluation year and fell 5.4% in 2025… |
| Greenfield's school could be closed or consolidated into Peterborough (P3.3, P10.1) | No proposal to close it appears from December 2023 to December 1, 2026. It was on the consultant's list of schools to keep and was written into the 2024 article's list to keep; the… |
| "Every March the ConVal budget goes up no matter what" (P4.1) | Mostly. The operating budget rose 1.35%, 6.34%, 4.62% and 1.43% from 2023-24 to 2026-27 (Peterborough's file), but the amount raised from taxes fell 3.55% in 2025-26 because more surplus… |
| ConVal costs more per child than districts outside the co-op (P4.1, P18.3) | Right. DOE's 2024-25 cost per pupil: ConVal $26,979.40, state $22,699.85; ConVal was 4th highest of 14 K-12 districts of similar size, 12.8% above the median of the other 13 (**derived**).… |
| Question 2 failed across the district although Greenfield voted yes (P4.2) | Right per the site's data: Greenfield 63.7% yes (569 to 324, unofficial), the district 52.90%, 60% needed. No separate board savings plan was found: the 2027-28 budget is a "status quo"… |
| Francestown "actually pulls out" (P4.3) | It already voted to: 77% yes in Francestown on March 10, 2026; it leaves July 1, 2027. The tuition agreement wasn't final on November 17, 2026. |
| The state "owes" ConVal more money from the lawsuit (P6.3) | No order to pay exists: the court found the $4,100 base amount unconstitutional and affirmed a $7,356.01 threshold on July 1, 2025 but reversed the order to pay it at once (library… |
| Nine towns share one high school and still have empty elementary seats (P13.3) | The seats are empty at every level; Sharon has no school; the Articles keep elementary schools in eight towns. Derived shares of 2023 floor-area capacity on December 1, 2026: Greenfield… |
| ConVal "keeps fighting over consolidation and town withdrawals" (P18.1) | One vote to allow closing four elementary schools (2024, failed 45% to 55%), two failed withdrawal votes (2025), one passed (Francestown, 2026) and one study dropped (Temple, 2025). No… |
| Private and charter families get "a tax break or voucher" (P18.2) | Education Freedom Accounts are the state's voucher-like program (26 Greenfield students on DOE's October 2, 2026 count, in Dublin's file); businesses get state credits for scholarship… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Agent 1 (`greenfield-elementary-and-families.md`):** ConVal's December 1, 2026 enrollment sheet gives Greenfield Elementary's classes: preschool 19 (2 teachers), kindergarten 13, grade 1 10, grade 2 15, grade 3 12, grade 4 14, total 83, one teacher per grade and no combined grades (raw/money/board/enrollment-2026-12-01-transcribed.txt; raw/money/img/enrollment-2026-12-01-p1.png; P1.3). On November 17, 2026 the…
- **Agent 2 (`south-meadow-and-buses-from-greenfield.md`):** the consultant's 2023 count that "FES, GES, and TES all currently have bus runs that take ~40 minutes" (first pickup to school; Chapter 5) and ConVal's draft 2027-28 pupil transportation budget of $3,781,092, up $144,731 (3.98%), with route optimization by the bus company and one other company under study (raw/money/prismatic/prismatic-ch5-conclusions.txt;…
- **Agent 4 (`conval-high-and-choices-from-greenfield.md`):** the board's Education Committee reported on November 17, 2026 on assessment results (NHSAS against NWEA, the gap between math and English scores, challenges with interventions and hiring) and on SAT scores and what the high school can do to improve them (item 5d in raw/money/minutes/sb-2026-11-17-excerpt.txt; P10.2, P12.3). The December 1 meeting materials…
- **Francestown's files (`money-and-fisd-finances.md`, `high-school-tuition-from-francestown.md`):** ConVal's draft 2027-28 revenue sheet counts $1,200,000 of Francestown tuition and its November 17 minutes say the tuition agreement was still under negotiation, the State Board had approved FISD's SAU plan, and the sale of Francestown Elementary and contents was expected in July 2027 (district-consolidation-history…
- **Dublin's file (`private-schools-efas-and-special-education-choices.md`):** a ConVal board member told the board on November 17, 2026 about the federal scholarship tax credit ("The State of NH opted into a scholarship program last year; SGO's. Guidance will be coming from the State.") and ConVal filed an amicus brief in the Rand appeal (items 5f and 7d in raw/money/minutes/sb-2026-11-17-excerpt.txt).
- **Greenfield agent 1 (`greenfield-elementary-and-families.md`):** GES's bus facts for K–4 (arrival 8:20–8:40, dismissal 3:25, students "generally arrive home between 3:50-4:20 PM"), the scheduled rides of up to 50 minutes in the morning and 39 in the afternoon (`district-transportation` 5 and 8), the STA rule that preschool through grade 2 children be met at the bus, and the open question whether First Friends…
- **Greenfield agent 3 (`money-and-governance.md`):** the district's pupil transportation line ($3,636,362, about 6.0% of the operating budget, Temple's district-budget-and-cost 1), the November 18, 2025 bus contract vote with a "27% increase in the contract" remark (`district-transportation` 14), and the November 17, 2026 minutes' item that STA and one other company are "looking at the optimization of routes"…
- **Greenfield agent 4 (`conval-high-and-choices-from-greenfield.md`):** the ConVal High athletics registration, fees and the robotics class are cited from Peterborough's and Hancock's files (`district-pe-outdoor-and-athletics` 2–3); the late bus that leaves ConVal High at 4:18 for Greenfield is `district-transportation` 11; the ConVal Athletics site has a "MS Football" page and no camps page.
- **Dublin's agent 5 (`private-schools-efas-and-special-education-choices.md`):** `district-transportation` 16 adds Greenfield's reading of RSA 194-B:2, V for Lionheart (ConVal is one cooperative district that includes Peterborough) to Dublin's district-transportation 4, and quotes the statute's sentence that charter attendance "shall not constitute assignment" under RSA 189:6 and 189:8.
- **Temple's `temple-elementary-and-families.md`:** its Not retrieved list says Temple's 2020 Census race and Hispanic origin counts were not retrieved because api.census.gov asked for a key; the data.census.gov table API returned the same tables without a key (for example `https://data.census.gov/api/access/data/table?id=DECENNIALDHC2020.P8&g=0600000US3301131540` for Greenfield; the geography code comes from the…
- **Peterborough's `south-meadow-support-and-choices.md` and Dublin's `south-meadow-and-buses-from-dublin.md`:** the Greenfield/Francestown late bus is readable as an image (Francestown read it; here `district-transportation` 11), which fills the gap in Peterborough's Not retrieved list for stop lists; South Meadow's staff directory on December 5 shows 20 paraprofessional titles (Dublin counted the same), and the…
- **Hancock's `great-brook-support-and-choices-from-hancock.md` (district-conduct-policies 1):** the ten-day limit on bus recordings is cited in `district-conduct-policies` 2 with a derived note on school vacation weeks.

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.revenue.nh.gov (2), www.dos.nh.gov (1), schoolsafetyresources.nh.gov (1), www.heavyconstructionacademy.com (1), nashuacc.edu (1), mccnh.edu (1), vlacs.my.site.com (1), vlacs.org (1), schoolboard.conval.edu (1), www.healthykidsprograms.com (1), conval.edu (1), www.fdmealplanner.com (1), app.smore.com (1), www.greenfield-nh.gov (1). Chrome pass, December 5, 2026 (one Sonnet agent for Greenfield, Temple, Lyndeborough and Mason): 5 facts added: ConVal policies IK and JG, the November 16 Education Committee minutes (no math interventionists), the November 19 minutes (over $12 million of middle school work), and the Rand v. State docket page. Still open: NH DOE's 2022 ConVal follow-up letter (a PDF on a site that blocks direct requests), ConVal policies IHBH, IHCD, EBCE, JJJ, AC and ACA, and the Greenfield menus and newsletter.
