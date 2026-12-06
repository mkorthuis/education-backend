# Milan: Research for Ask NH Education Facts

Cited facts and figures for answering Milan, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Milan's students attend the Milan School District (SAU 20, shared with Dummer, Errol and the Gorham Randolph Shelburne Cooperative): Milan Village School (preschool to grade 6) at 11 Bridge Street. Students in grades 7–12 go to Berlin Middle High School under a tuition agreement (SAU 3's Berlin district; buses run only to Berlin) or, by parents' choice, to Gorham Middle High School, with career programs at Berlin's career center and White Mountains Community College in Berlin.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `milan-buses-care-and-calendar.md` | Milan's Buses, Routes, Storm Closings and the Ride to Berlin; Milan's Contract With Berlin: Transport, Rules and Discipline; The 7th-Grade Form and Choosing Berlin or Gorham; Non-Resident Students, Divided Homes and Gorham's Elementary School; Milan's School Day, Care, Calendar and Absences; What Milan Spends on Transportation; Power Outages and Emergency Plans at the School; The School's Internet Contract; Early Care and Child Care Near Milan | 13 | 49 | 7 | 0.6 MB |
| `milan-grades-7-12-berlin-and-gorham.md` | What Milan's 2017 Tuition Agreement With Berlin Says About Milan…; Special Education Terms for Milan Students at Berlin; Moving to a New District or State With an IEP; Homeschool, Charter and Private School Students and Milan's Programs; NHIAA Rules on Residence, Home-Educated Students and Younger Athletes; Hockey and Football at Berlin and Gorham; Milan Recreation Department Sports; Advanced Courses, Career Exploration, Life Skills and Study Skills…; Progress Reports and Grade Notices at Berlin and Gorham | 15 | 39 | 5 | 5.0 MB |
| `milan-village-school-and-families.md` | Milan Village School's Classes, Staff and Nurse; Curriculum, Reading Help and Tests at Milan Village School; Special Education Staff and Services at Milan Village School; Counseling and Behavior Support at Milan Village School; Music, Art, Gifted Students, Math Placement and Languages at Milan…; Gym, Recess, Skiing and Outdoor Learning at Milan Village School; Bullying Reports and Follow-up at Milan Village School; Milan Village School's Meals, Applications and Meal Charges; Public Preschool Programs by District | 16 | 68 | 4 | 0.6 MB |
| `money-and-governance.md` | Why the budget rises.; The tax rate fell, the dollars rose.; The building.; Berlin and Gorham.; Governance. | 9 | 56 | 9 | 1.8 MB |
| **Total** | | **53** | **212** | **25** | **8.0 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.37 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Milan"`): 212 facts, 25 tables, 25 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 39 partial, 21 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Milan 173, town Milan 17, district Berlin 7, (no place) 5, district Gorham Randolph Shelburne Cooperative 5, town Berlin 3, district Errol 1, sau 20 1.
- **Pending facts:** 1 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 8.0 MB; each is under 100 MB.
- **Quotes:** 617 of 646 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Since Question 2 passed in the Milan School District in November 2026 (66.5% yes, above the 60% needed), the statewide s… (`money-and-governance.md` fact 11) | `raw/money/site-data-queries-2026-12-05.txt`: every figure in the fact found in the saved copy |
  | In August 2026 the Milan principal told the school board that 71% of classroom teachers were certified and three were wo… (`milan-village-school-and-families.md` fact 5) | `raw/school/minutes/milan-school-board-minutes-2026-08-11.txt`: every figure in the fact found in the saved copy |
  | Milan Village School's building plan workbook (created December 10, 2021) lists the school as built in 1948 with additio… (`money-and-governance.md` fact 1) | `raw/money/milan-school-building-plan-workbook.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 35 facts have every figure there; 3 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 46 derived facts were skipped.
- **Unmatched figures (main session):** figures of four or more digits that the script could not find in the cited copy were searched for in the town's other raw copies; the ones that stayed unmatched were traced by hand and none was wrong: $105,025.66 (the August 11 minutes print "$105.,025.66", a typo in the source). Percentages and rates under four digits were not checked.

## Premises checked

| Question says | What the sources show |
|---|---|
| Milan's bus goes to Berlin for the oldest child, and a family "past Cedar Pond" needs an early pickup (P1.1) | **Buses to Berlin: true. Pickup times: not posted.** The school contracts with the Milan Bus Company for three routes (Milan Hill, Route 16, East Side) and posts no times or stops… |
| The site shows only a preschool program at the school's address (P2.1) | **True.** The school's handbook describes no before- or after-school care for kindergarten to grade 6; its only extended-hours pointer is to the Gorham Community Learning Center (GCLC) for… |
| Early drop-off for a 7:00 a.m. shift in Berlin (P2.3) | **No source shows one.** The school's doors and playground open at 8:00 a.m. (district-school-day-and-calendar 1). No licensed program in Milan, Berlin or Gorham lists a weekday opening… |
| A "64-square-mile town" (P5.2) | **Right.** The Census Bureau's 2020 Gazetteer gives Milan 63.688 square miles of land and 0.759 of water, 64.447 in all (**derived** sum; town-community-profile 1). The district's… |
| 6th graders fill out a form for 7th grade; Milan kids can choose Berlin or Gorham, "or is it pretty much… (P6.1) | **A form exists, and Berlin is the default.** Every 6th grader's family gets the 7th Grade Student Registration Form each year; a request for any district other than Berlin must be in… |
| How early a delay or snow day is called (P7.2) | **Not stated for Milan.** The handbook and policy EBCD give no deadline; only the Superintendent may call it, and families are told through ParentSquare, radio and TV. The Gorham schools'… |
| Afternoon rides to Berlin are "rowdy" (P10.2) | **Can't be judged from sources.** Milan has written bus rules, referral steps, cameras and an appeal route; Berlin's buses have their own rules (Berlin file). The school reported one bus… |
| Kids are "counted absent" when a storm knocks out power and they can't do remote work (P13.2) | **No storm-specific rule found.** A remote day may be used only when weather makes travel unsafe and only after the Superintendent confirms a plan lets "all students" take part; other… |
| Tuition into "Gorham Elementary" (P14.1) | **Edward Fenn School is Gorham's elementary school (kindergarten to grade 6).** Milan's tuition agreement and choice process cover grades 7–12 only; Gorham's policy lets a non-resident… |
| The calendar is "slightly different" from Berlin's and Gorham's (P15.2) | **True, by a few days.** Milan's and Gorham's cooperative calendars match except two election days; Berlin's differs from Milan's on three dates (district-school-day-and-calendar 5–8,… |
| Shared custody between Milan and Berlin (P17.1) | **Policies exist; the bus arrangement isn't described.** Milan's policies point to the Superintendent for transport requests and say a decree or written parents' agreement can set the… |
| A late bus in Berlin after sports or help (P17.3) | **None found.** The 2017 contract has Berlin give Milan students the transportation it gives its own students "between the Berlin School District school ... and athletic events and field… |
| Poor high-speed internet on some back roads (P20.2) | **Few locations are still unserved by the state's count.** The state's June 2025 BEAD list has 9 eligible locations in Milan, against 43 in Dummer and 78 in Errol; no road-level source was… |
| Berlin "High" has shop, welding and diesel classes, and kids "wait until junior year" (P1.2) | **Partly right.** Berlin's two-year career programs (Auto Technology, Building Trades, Welding and others) begin in grade 11, but quarter-long introductory courses (including Intro to… |
| A new IEP team at Berlin; "start all over" (P4.2) | **No source says the IEP restarts.** Federal and state rules require an IEP in effect at the start of each school year (library special-ed-moving-with-iep 4). Milan's 2017 agreement bills… |
| Berlin lists six AP courses (P6.3) | **Six in the Program of Studies, five on the College Board's ledger for 2026-27** (Berlin's school-programs-after-grade-6 1–2, 11). Berlin also offers up to three free VLACS credits, and… |
| Milan kids can play hockey and football "on Berlin's teams" (P8.2) | **Hockey yes, football not confirmed.** The NHIAA's 2026-27 hockey alignment lists Berlin-Gorham (boys) and Berlin-Gorham-Kennett (girls) (district-pe-outdoor-and-athletics 2). Berlin's… |
| "Milan Rec" is a school program (P9.1) | **It is a town department.** The Town of Milan's website lists the Recreation Department (address 20 Bridge Street, with a director and an email); its programs are for residents of Milan… |
| Few private schools within a reasonable drive of Milan (P9.2) | **Some exist.** Unity Christian School (kindergarten to grade 12) is about 8 road miles away in Berlin, and Salve Regina Academy (preschool to grade 8) 14 miles away in Gorham… |
| The jump from "a tiny 6th-grade class" to Berlin's 7th grade is a "shock" (P10.1, P20.1) | **The size gap is real; the "shock" can't be measured.** Milan Village School had 15 students in grade 6 in October 2024, Berlin Middle School had 94 in grade 7 and Gorham Middle School 24… |
| Berlin lets a student do a "work-study or co-op" (P13.1) | **Berlin's route is an "extended learning opportunity" (ELO), up to five credits** (Berlin's school-programs-after-grade-6 7, 17). Federal rules bar most logging jobs for anyone under 18… |
| "Does anyone actually call me" when a student is failing (P17.2) | **Not found.** Berlin gives students progress reports every three weeks (district-family-communication 1) and has a parent portal (Berlin's elementary file); no page read promises a call. |
| Milan kids can take "free" college credits in 11th or 12th grade (P18.3) | **Free only for up to two courses a year, in grades 10–12, subject to funding** (Berlin's school-programs-after-grade-6 1; library dual-enrollment-rules 7); Milan's policy says the… |
| Fewer Milan kids go to college than ten years ago (P19.2) | **Can't be answered for Milan.** The state's plan counts are by high school, not by town; see the Berlin and Gorham tables and the shares (high-school-outcomes 1–3). |
| "only around 125 kids at Milan Village School" (P1.3 (agent 4)) | About right if preschool is counted: the principal reported 128 students in November 2025 and at the August 28, 2025 opening, while the state counted 108 in kindergarten to grade 6 on… |
| Kindergarten and first-grade classes of 10 to 13 (P2.2) | Fits: one teacher is listed for each grade, and the site shows 13 and 13 in October 2024 and 10 and 13 Milan residents in October 2025, plus Dummer's students. Help for a child behind in… |
| Special education staff are shared with Gorham and Errol through SAU 20 (P4.1) | Partly. Milan's special education teacher, speech pathologist, occupational therapist and psychologist are on Milan's staff list, and the SAU directory shows separate speech and… |
| Free breakfast and lunch for everyone (P4.3) | Not so: meals are sold, families apply for free or reduced-price meals each year, and the federal community eligibility list shows no SAU 20 school using it in 2024-25. The principal… |
| Math and science scores against other small towns (P6.2) | 2026: math 43% and science 29% proficient against 44% and 38% statewide; among 23 comparable small schools Milan's math is 17th, reading 18th and science 15th of 18 (derived)… |
| Preschool and kindergarten numbers "dropping" (P7.1) | Kindergarten has been 11 to 18 a year since 2015 and was 13 in each of the last two counts; the principal reported 7 more students in September 2026 than a year earlier. Preschool: the… |
| Teachers have what they need for behavior and big emotions (P7.3) | Mixed: PBIS, a counselor, CPI training and a sensory space exist, but the behavior interventionist resigned in summer 2026, the counselor is away until February 2027 and the principal said… |
| "Cut a lot of the fun stuff like music and gym" (P8.1) | No cut to music, PE or art is named in the budget minutes; each is once a week and one teacher is listed for music, PE and art, but in October 2026 the music position was hard to fill. The… |
| Seniors volunteering to read with the kids (P9.3) | No such program was found. The school has a volunteer application and background check, a veterans' breakfast and a grade 6 community dinner for senior citizens… |
| A 5th grader "bumped up" in math (P10.3) | No placement or acceleration process is posted for the elementary grades (district-enrichment-and-advanced-learners 6). |
| A real PTO and parent community (P12.2) | Yes, but small: the PTO has no officers (team approach), meets on weekday afternoons and runs evening family nights (district-volunteers-and-partners 3-5). |
| Outdoor and nature programs (P12.3) | Yes: Learn to Ski, tubing, an outdoor curriculum, field trips and the new Milan Town Forest (district-pe-outdoor-and-athletics 2-6). |
| Bullying on the playground or bus is followed up with parents (P14.2) | The policy says parents of both children are told within 48 hours and again with the result; it covers buses. The school reported no bullying for 2025-26 (district-conduct-policies 1-4). |
| A nurse all day every day, or split across schools (P14.3) | Five days a week for seven hours a day, and not listed as shared (district-classrooms-and-staff 4). |
| Chromebooks all day or balanced (P16.2) | Chromebooks, a technology class and pen-and-paper writing are all documented; hours a day are not (district-technology-and-phones 2-3). |
| A gifted program (P18.1) | None in the federal data for fall 2023 and none posted (district-enrichment-and-advanced-learners 5). |
| Foreign language before 7th grade (P18.2) | None found; policy IHAH starts world languages in middle school (district-enrichment-and-advanced-learners 7). |
| "Only around 125 kids at Milan Village School" (P1.3) | About right for the school's own counts: the principal reported 116 (August 2023), 121 (2024) and 128 (2025) on opening day, counts that may include preschool and the students Dummer sends… |
| The budget "keeps going up every March" (P1.3) | Yes in dollars: FY2024 actual $3,744,805.96 to FY2027 proposed $4,787,580 (+27.8%, **derived**), with +7.6% for FY2026 and +2.4% for FY2027; the voters passed the 2025 budget 34 to 15… |
| A split of the tax bill between Milan Village School and "what we pay Berlin" (P3.1) | The district does not report a split of the tax. Tuition for grades 7-12 is 38.1% of the FY2027 budget (Berlin 28.3%, Gorham 9.8%, **derived**); Gorham is also paid, since 19 of the 75… |
| "Losing kids to homeschooling or state vouchers" (P3.2) | The site shows 3 Education Freedom Account students in the state's FY2027 base-aid count (5 in FY2026); the district's counts grew (up 14 on the first day in 2025, seven more in 2026).… |
| A coming "huge roof or boiler bond" (P3.3) | None found: the roof was done in 2018 and its bond was paid off in 2022; the 2021 survey called the roof new; the boilers were rated critical in 2021, needed repeated service in 2025 and… |
| A "say" in Berlin's budget (P5.1) | No vote: the contract gives an annual advisory joint meeting and a vote of Milan voters on changes to how tuition is charged. Berlin's city council sets its school budget total. |
| Gorham instead of Berlin for grades 7-12 (P5.3) | Families may already choose Gorham (19 of 75 students in 2026-27). No study pricing a full move was found; at 2026-27 rates the tuition is nearly equal (**derived**). |
| Paying "the exact same rate as a family with three kids in school" (P11.1) | Yes, the rate per $1,000 is the same; the town's elderly exemption ($20,000 to $40,000 off assessed value, income limit $18,400 single or $26,400 married in 2024), veterans' credits and… |
| "SAU 20 central office" cost (P11.3) | SAU 20 budgets $1,068,251 and assesses Milan $205,625 (21.8% of what it assesses its districts, 4.3% of Milan's budget, **derived**). |
| Consolidating with "Dummer or Gorham" (P15.3) | Dummer has no school: it sends its elementary students to Milan Village School under an area agreement; a 2013-14 study of a cooperative with Gorham and Dummer did not go forward. |
| Teachers earn more "ten minutes down the road" (P16.1) | In the state's 2026 data Milan's average ($45,666.90) is below Berlin's ($72,324) and the Gorham cooperative's ($63,295); Milan's bachelor's range tops at $50,350 against $77,474. |
| "Every year people argue about the school warrant articles at the March meeting" (P19.1) | In 2025 49 ballots were cast on the budget (34 to 15) after a $200,000 cut failed 6 to 32; a $35,000 Gorham bus article was rejected; in 2024 a $50,000 reserve amendment failed. |
| A per-pupil cost against "Dummer, Errol and Gorham" (P19.3) | Dummer has no school and no figure; it pays Milan's $22,516.34 rate. The site's FY2025 figures: Milan $22,516, Errol $40,487 (twelve students in 2025-26), Gorham cooperative $26,560. |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Berlin file `elementary-and-families.md` (district-transportation 8):** Berlin's bus run sheets for 2026-27 are in a Google Drive folder (https://drive.google.com/drive/folders/1Eb4R5yjyY6KNCD87PhOECJZTsukG8aRu) listing Bus 16, 23, 24, 25 and 26 as PDFs; they list home stops and weren't read here, and nothing suggests Milan's bus company's routes are among them. Berlin's public calendar feed…
- **Berlin's middle-high-and-support.md, district-pe-outdoor-and-athletics 1:** it lists football among Berlin's teams from ArbiterLive's "All Teams" list; the "Active Teams" list has no football, the team's 2026-27 page has no games or players, and the NHIAA's 2026-27 football alignment lists no Berlin team (this file's district-pe-outdoor-and-athletics 1). Its statement is true of the list but should not be read as…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.mvsnh.org (4), www.fidiumfiber.com (3), www.sau3.org (3), www.berlinnh.gov (2), www.sau20.org (2), www.consolidated.com (1), broadbandnh.sr.unh.edu (1), unh.academicworks.com (1), www.nhes.nh.gov (1), sites.google.com (1). Chrome pass, December 5, 2026 (one Sonnet agent for Lincoln, Woodstock, Lisbon and Milan): 1 fact added: Fidium's June 19, 2026 release names Milan. The principal's letter and annual report on the school's site are deleted Google Docs, and the Notch FM link is broken. Berlin's bus-run PDFs and policy documents are PDFs Chrome cannot read.
