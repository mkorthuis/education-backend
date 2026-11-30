# Newfields: Research for Ask NH Education Facts

Cited facts and figures for answering Newfields, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Newfields' students attend Newfields Elementary School (NES; kindergarten to grade 5) in the Newfields School District, then the Cooperative Middle School (grades 6–8, in Stratham) and Exeter High School (grades 9–12) in the Exeter Region Cooperative School District, all in SAU 16, with the Seacoast School of Technology in Exeter as the career center.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `exeter-high-from-newfields.md` | Getting From Newfields to Cooperative Middle School, Exeter High and…; Newfields at Exeter High: Share of Students, Advanced Courses and…; Seacoast School of Technology Seats, Sports and Apprenticeship Ties…; Class Sizes, Freshman Classes and Group Projects at Exeter High; College Counseling, Early Warnings, Mental Health Help and Plans…; 504 Plans at Exeter High; What Is and Isn't Published About Newfields Graduates; Private and Charter High Schools Reachable From Newfields | 8 | 43 | 3 | 1.7 MB |
| `money-and-governance.md` | Budget and cost.; Two budgets.; Buildings and bonds.; People and votes. | 13 | 71 | 11 | 18 MB |
| `newfields-curriculum-support-and-cms.md` | From Newfields Elementary to Cooperative Middle School; Science, Math and Test Results at Newfields Elementary; Classrooms, Grade Groupings and Staff; Speech, Therapy, Reading Help and Moving to CMS; Arts, Music, STEM and Languages at Newfields Elementary; Devices, Screen Time and Phones; Newfields's Rules and Access to CMS Programs; Education Freedom Accounts in Newfields; CMS Point People, Tutoring, Welcome and English Learners | 11 | 57 | 3 | 5.9 MB |
| `newfields-elementary-and-families.md` | 18 topics, 78 facts, 1 number table.; Sent to outside services; Searches used | 18 | 79 | 1 | 25 MB |
| **Total** | | **50** | **250** | **18** | **51 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.49 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Newfields"`): 250 facts, 18 tables, 18 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 46 partial, 14 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Newfields 158, district Exeter Region Cooperative 46, town Newfields 32, sau 16 9, district Diocese of Manchester 3, district Great Bay Charter School 1.
- **Pending facts:** 24 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 51 MB; each is under 100 MB.
- **Quotes:** 622 of 642 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Newfields School District has no bonds or notes outstanding: its FY2025 financial report lists only compensated absences… (`money-and-governance.md` fact 7) | `raw/money/nes-afr-2025.txt`: every figure in the fact found in the saved copy |
  | The paraprofessional contract's wage scale rises 3.5% in 2026-27, 4.5% in 2027-28 and 4% in 2028-29 with every eligible… (`money-and-governance.md` fact 11) | `raw/money/cba-wage-scales-transcribed-2026-27.txt`: every figure in the fact found in the saved copy |
  | The board has weighed LED lighting for the school: the cost was $94,609 less a $16,364 rebate in December 2025, with a 1… (`money-and-governance.md` fact 12) | `raw/money/nfsb-minutes-2025-12-04.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 27 facts have every figure there; 12 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 95 derived facts were skipped.
- **Done in review:** Brentwood's `swasey-and-families.md` quotes the superintendent's remark that Swasey's $3.85 lunch is "over NES"; a note now gives NES's own $4.15 price (this file).

## Premises checked

| Question says | What the sources show |
|---|---|
| There is a late bus back to Newfields from CMS (P2.3) | **Yes, with limits.** Two late buses leave CMS between 4:10 and 4:15 p.m.; Bus 1 has one Newfields stop, the Newfields Country Store, not a street or Newfields Elementary. Clubs that end… |
| EHS starts around 7:00 or 7:30 (P6.3) | **7:30 is right.** EHS's hours are 7:30 a.m. to 2:30 p.m.; its main office opens at 7:00 (Exeter file, district-school-day-and-calendar 1). No pickup time for Newfields is posted anywhere… |
| SST programs fill with Exeter kids first (P7.1) | **Not shown.** No SST page, handbook or viewbook sets aside seats for a sending school or town; priority goes to applications received by the deadline. Exeter High's students are about 51%… |
| A student can start welding or culinary arts as a sophomore (P7.1) | **Partly.** Rising sophomores may apply to any program on a space-available basis; most students start as juniors (cte-center-programs 3). |
| SST costs core credits or a varsity sport (P7.2) | **No rule found that does.** SST courses count 8 credits a year at EHS, every SST session ends before 2:30, and no SST or EHS page bars SST students from teams (Exeter file,… |
| Exeter High might cover the cost of a Great Bay class (P11.3) | **No.** Board policy LEB says the district "will not be responsible for any tuition, fees, or other associated costs"; the state's Early College scholarship covers up to two courses a year… |
| Exeter's math and physics track is comparable to the private schools' (P13.1) | **Partly.** EHS offers AP Calculus, AP Statistics, Honors Calculus II and AP Physics I; St. Thomas Aquinas lists AP Calculus BC/Multivariable and AP Physics C: Mechanics, which EHS does… |
| A private school student might get town busing (P13.2) | **None found.** The cooperative's policy says private school transportation is integrated "when required by law"; its FY27 budget has no such line; St. Thomas Aquinas's free bus has no… |
| EHS publishes freshman class sizes (P13.3) | **No.** No class size for EHS is published; the principal estimated "perhaps 20-24" without more investigation (district-classrooms-and-staff 1). |
| Outcomes can be seen by town (P16.2) | **No.** EHS reports its graduates as one group, and the state's plan categories have no trade or apprenticeship line (high-school-outcomes 1–3). |
| Exeter High has only college counselors (P17.1) | **No.** Seven counselors, four social workers and a licensed clinical mental health counselor run the RISE Center (Exeter file, district-student-support 1–6); long-term therapy is by… |
| A per-pupil cost "over $27,600" (P4.1) | Correct. The 2026 warrant gives $27,661 for 2024-25 and NH DOE's figure in the site is $27,660 (FY2025). |
| "111 kids" and "a 110-student school" (P4.1, P20.1) | NH DOE counted 115 at Newfields Elementary in 2024-25 and SAU 16 counted 110 in kindergarten to grade 5 on November 2, 2026. The school's website still says "approximately 125 children".… |
| Two school budgets, local and cooperative (P4.2) | Correct: two districts with separate boards and ballots on March 10, 2026. Newfields's two parts were 49.7% and 50.3% of its 2025 school tax and are estimated to rise by about the same… |
| A paraprofessionals' contract "in this year's warrant" (P5.3) | It was in last March's warrant (Article 3, passed 295 to 178, covering 2026 to 2029). The March 2027 warrant is not posted; the teachers' contract (to August 31, 2027) is being negotiated. |
| A "surprise million-dollar bond" for roof, boiler or septic (P9.1) | Not found. The bonds were for the safety project: $1.4 million in 2025 (amended to $1.00), $500,000 in 2026 (failed), about $250,000 now planned. The roof over two classrooms was replaced… |
| Newfields "subsidizing their growth" (P9.3) | Not supported by the counts: students living in the other five cooperative towns fell 6% to 21% from 2019-20 to 2025-26 while Newfields's stayed level; Newfields's 5.5% of taxes is close… |
| Enrollment "shrinking" (P16.1) | The school fell from 138 (2015-16) to 101 (2019-20), recovered to 115 (2025-26) and counts 110 this fall; all resident students are level at 242 since 2019-20 (derived). |
| A "three-seat" school board (P19.2) | Correct: three members, one seat up each March; the town also has one of nine cooperative board seats (term to 2027). |
| A voted-down article cuts class sizes, repairs or specials (P19.3) | A failed budget would have meant the default budget, $37,236 (1.0%) below the proposal, on lines such as pay for the principal and maintenance, software, bus contract and professional… |
| A risk of the state or town closing the school (P20.1) | No proposal, study or petition was found; closure requires a majority vote of the voters served (RSA 194:3-f, from October 8, 2026); sources give the state no power to close for low… |
| Redistricting with Exeter and Stratham (P20.3) | No redistricting proposal was found; students move to the cooperative's schools by the cooperative's structure. |
| Science proficiency of 29% at NES (P2.2 (agent 2)) | It is the spring 2025 result; spring 2026 was 60% (site data). |
| "a tiny 110-kid school" (P2.1) | **Right.** SAU 16's November 2026 report counts 110 students in kindergarten through grade 5; the state's 2024-25 count is 115; the school's own page says "approximately 125." CMS had 945… |
| "The 2026 warrant sheet said science proficiency at NES was only 29%" (P2.2) | **Right, and out of date.** Article 2 of the 2026 warrant prints "ELA Proficiency: 73%; Math Proficiency: 57%; Science Proficiency: 29%." Those are the spring 2025 results (**derived**… |
| "only one or two classes per grade" (P3.1) | **Not stated.** SAU 16 counts 12 to 25 students in each NES grade in November 2026 (110 in all); no source says how many classrooms the school runs per grade. |
| Whether speech, OT and reading specialists are "full-time" and in the building (P5.1) | **Partly.** The staff directory lists a reading specialist and a special education teacher but no speech-language pathologist or therapist. The draft FY27 budget has a speech pathology… |
| Arts, music and foreign language (P8.2) | **Art yes; music and language not shown.** The directory lists an art teacher; no music teacher is named; no world language is taught at NES (first language classes are CMS's grade 7–8… |
| Whether many Newfields families use EFAs (P11.2) | **A small share.** NH DOE's counts show 21 Newfields EFA students in 2025-26 and 22 in 2026-27, up from 3 in 2024-25; against 242 resident public school students that is about 9%… |
| ESL students "pulled out of class" or "built into the regular day" (P14.2) | **Both models exist in SAU 16's Lau Plan** (pull-out or push-in). The state counts no English learners at Newfields since 2014-15, and none in the monitoring period since 2016-17. |
| Families may be "driving to Exeter or Newmarket" for four-year-olds' preschool, and there is no town program (P1.1) | Right that there is no town program: NES has no in-house preschool, and its preschool page lists six outside "community partners" for preschoolers who get special education. The only… |
| NES runs 8:40 to 3:00 (P1.2) | Right: the school's contact page says "School Hours: 8:40am - 3:00pm". The staff handbook has children arriving from 8:15 and parent pickup starting at 3:10. No before- or after-school… |
| Kindergarten registration timing and "full-day every day" (P1.3) | Registration is an online "New Student Registration 2026-2027" form plus the office (603-772-5555). No kindergarten deadline, orientation date or day-length statement is posted.… |
| Redistricting talks or classroom splits (P8.1) | No redistricting: Newfields runs one K-5 school, so there are no zones to redraw, and no board, committee or newsletter item in 2026 mentions redistricting. Class sizes are an issue: on… |
| SAU 16 may evaluate a 3-year-old in Newfields (P10.1) | Not found. NES's preschool page describes a screening and a referral for a formal evaluation, and the Child Find notice says referrals for children not yet in kindergarten go to the… |
| Drop-off on Piscassic Road "looks tight" (P10.2) | The district agrees it is a problem: its safety committee's scope names walkers crossing Piscassic Road through an active two-way driveway and fire department property, morning glare,… |
| No early drop-off before 8:40 (P15.1) | Partly wrong: staff supervise a drop-off from 8:15 a.m. ("Wake Up Wellness"). There is no care before then, and no neighbor carpool network was found. |
| Locked vestibules, cameras, resource officer (P18.1) | Key-card locks on NES's four main outside doors were listed in 2020; the board's policy allows cameras with posted signs; no source describes a vestibule. NES has no resource officer: SAU… |
| A resource officer shared with Exeter (P18.2) | No. Newfields has its own police department (four full-time and four to six part-time officers when fully staffed), which trains at NES and teaches D.A.R.E. to fifth graders. |
| Lunch every day (P15.2) | NES charges $4.15 a lunch in 2026-27 (raised from $4.00), with only two choices a day, and lunch from home is allowed. |
| Newfields may have a different schedule than Exeter (P15.3) | Partly: one SAU 16 superintendent decides delays and closings for all districts, so a storm decision is the same, but the calendars differ on a few days (NES has no school on April 15,… |
| "110" or "111" students (P2.1, P4.1 (for another file)) | SAU 16's November 2026 enrollment report counts 110 in kindergarten to grade 5; NES's home page says "approximately 125 children" and its older "School Life" page says "about 111 students"… |

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: drive.google.com (3), www.education.nh.gov (2), www.sau16.org (2), WWW.REVENUE.NH.GOV (1), nes.sau16.org (1), www.activekids.com (1), cms.sau16.org (1), jwt.nh.gov (1), www.exeterdayschool.com (1), www.kidlogicnh.org (1), www.seacoastteach.com (1). Not yet opened in a browser.
