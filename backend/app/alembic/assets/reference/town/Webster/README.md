# Webster: Research for Ask NH Education Facts

Cited facts and figures for answering Webster, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Webster's students attend Webster Elementary School in town (the questions say 88 children), then Merrimack Valley Middle School and High School in Penacook (grades 6–12), all in the Merrimack Valley School District (SAU 46, with Boscawen, Loudon, Penacook (Concord) and Salisbury), with the Concord Regional Technical Center for career programs.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `merrimack-valley-high-from-webster.md` | Getting Into the CRTC and the Winnisquam Career Center From Webster; MVHS Sports and a CRTC Class; School Sports Rules: Concussions, Medical Coverage and Cooperative…; Webster's High School Buses, Missed Buses and Getting Home After…; MVHS Tardiness and Attendance Rules; Math Placement, Enrollment, FFA and Early Work and College Examples…; Moving Among Webster, Boscawen and Penacook; Who to Call at MVHS; Scholarships on MVHS's List and Webster | 11 | 32 | 2 | 6.1 MB |
| `money-and-governance.md` | Webster's tax bill; Budget and special education; The school building and the merger vote; Voice and votes; Seniors; Choices and community | 14 | 52 | 8 | 3.1 MB |
| `webster-elementary-and-families.md` | Webster Elementary's School Day, Drop-Off, Early Release and Delays; How Webster Elementary Reaches Families: Storm Notices, Early…; Before- and After-School Care for Webster Elementary Children, and…; Preschool for Webster Children; Kindergarten Day Length by District; Webster Elementary's Classes, Grade Groups and Staff; Webster Elementary's Counselor, Nurse, English Learner Help,…; Who May Take a Student Out of Webster Elementary, and Permission Slips; Meals at Webster Elementary: Prices, Applications, Weekend… | 14 | 69 | 6 | 10 MB |
| `webster-support-and-merrimack-valley-middle.md` | Webster's Middle and High School Buses, Late Buses and the Drive to…; Webster's Winter Road Policy, Road Agent and Road Surfaces; Who Provides Special Education and Speech Services at Webster…; Webster Elementary's Results Next to Hopkinton's; Webster's Fifth Graders and the Move to Merrimack Valley Middle School; Math Above Grade Level, STEM Classes and Clubs at MVMS; MVMS Teams, Practice Times and Eligibility; Homeschooled Students at MVMS and WES, and What Families File; Alma, the Parent Portal at WES, MVMS… | 10 | 41 | 4 | 1.2 MB |
| **Total** | | **49** | **194** | **20** | **21 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.33 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Webster"`): 194 facts, 20 tables, 20 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 30 full, 30 partial.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Merrimack Valley 140, town Webster 40, district Concord 4, (no place) 3, town Concord 2, district Winnisquam Regional 2, town Berlin 1, district Hopkinton 1, district Kearsarge Regional 1.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 21 MB; each is under 100 MB.
- **Quotes:** 547 of 588 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | NH REALTORS' October 2026 Local Market Update covers 127 areas but has no report for Webster ("The report requested is n… (`money-and-governance.md` fact 1) | `raw/money/nhar-lmu-Hopkinton-2026-10.txt`: every figure in the fact found in the saved copy |
  | Merrimack Valley's 2025–2034 capital plan lists $260,000 of work at Webster Elementary, the smallest of the five element… (`money-and-governance.md` fact 1) | `raw/money/mvsd-cip-2025-2034.txt`: every figure in the fact found in the saved copy |
  | The 2021 facility study found six class divisions at Webster Elementary, "one for each grade level," with students group… (`webster-elementary-and-families.md` fact 3) | `raw/elementary/nhsaa-2021-ses-wes-facility-study-wes-excerpt.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 39 facts have every figure there; 3 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 74 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| "Welding or heavy equipment" classes at the CRTC (P3.1) | **Welding yes, heavy equipment no.** Welding Technology I is new for 2026-27 (second year from 2027-28). None of the CRTC's 13 first-year programs, and none of the Winnisquam Career… |
| The district buses him to the CRTC (P3.1) | **Yes.** The CRTC says transportation for sending schools is free, and MVHS requires students to use school transportation to it (cte-center-programs 6; Boscawen file: cte-center-programs… |
| "Half the day" in a trade program (P3.2) | **One 90-minute block each school day,** not half a day: CRTC courses meet "90-minute classes 5 Days/Week" for 2 credits, and students "spend part of each school day" there… |
| There may be a late bus (P10.2) | **No.** No late or activity run appears in the route folder or MVHS's handbook; Webster's buses leave MVHS at 2:37 p.m. (district-transportation 1–2; Loudon file: district-transportation… |
| "The new district open-enrollment policy" and crowding (P15.3) | **A March 2026 vote, not a board policy,** and no crowding shows in the data. Voters adopted Article IX on March 5, 2026 (0% of residents may leave on district funds; non-residents limited… |
| A student "ready for geometry or algebra II after 8th grade" (P16.2) | **MVMS grade 8 math is one grade-level course,** not Algebra I. MVHS's Geometry and Algebra II require the competencies of Algebra I and are open in grades 9–12; how a student with Algebra… |
| The Learning Center is "only for kids in trouble" (P17.1) | **Not how the district describes it:** it is for students "who benefit from a smaller setting," placement is an administrator-started top step after teacher and counselor supports, and it… |
| A move to Boscawen or Penacook changes his high school (P17.2) | **No, within the district.** Webster, Boscawen and Penacook are all in the Merrimack Valley School District, which sends them to MVHS; Concord says two school districts serve the city,… |
| MVHS "still" has an FFA chapter (P18.1) | **No FFA chapter or agriculture course was found.** Granite State FFA's 12 chapters include none for Merrimack Valley; the Winnisquam Career Center has an FFA chapter and agriculture… |
| EFAs are "only for private school kids" (P18.2) | **No.** Any New Hampshire child eligible for public school can have an EFA, with no income limit, but EFA parents agree not to enroll the child full time in the resident district's public… |
| NHTI in Concord offers diesel technology (P18.3) | **No diesel program found at NHTI.** In the Community College System, the diesel heavy equipment degree is at White Mountains Community College in Berlin; NHTI's agriculture programs are… |
| "folks voted down combining Webster and Salisbury elementary schools" (P2.2) | Yes, with limits. A petitioned article asked voters at the March 5, 2026 district meeting to let the board merge the two schools starting in 2027-28; the district's lawyer said it was… |
| The cost "to keep our own building running" (P2.2) | No source gives a cost for running Webster Elementary alone. The district runs all five elementary schools from one budget; 27 lines of the 2026-27 budget are labeled WES and total… |
| "special ed costs squeezing the district's reserve fund" (P5.2) | Partly supported. The special education trust held $0 before voters added $500,000 on March 5, 2026 (its earlier $500,000 went toward the 2023-24 overspending). The district's report for… |
| "a $51.9 million budget and a big teacher contract raise right after ... a $2 million overspend" (P8.1) | The $51,893,330 budget is correct (voted March 5, 2026, 352–104, up 3.38%). The overspend was in 2023-24 and was reported in early 2025; voters then cut the 2025-26 budget to the prior… |
| "a 6% cap on school tax increases" (P8.2) | Not quite. In Question 2 the 6% applies to SAU central office spending as a share of district appropriations. The school tax cap is the prior year's levy grown by inflation and new… |
| "Penacook and Boscawen have so many more residents" (P11.1) | Yes in students (33.11% and 22.15% of average daily membership against Webster's 9.01%), but each of the five original towns has 2 of the 11 board seats, so Webster holds 18.2% of the… |
| "a Saturday morning meeting" (P11.2) | Not for the school district. The 2026 district meeting was Thursday, March 5, at 7 p.m. at the high school in Penacook (polls 11 a.m. to 7 p.m. for officers). Webster's own town business… |
| "voters turn down the SB2 ... petition" (P11.2) | Yes: 158 yes to 310 no on March 5, 2026 (three-fifths needed). No source gives voters' reasons; the speeches and hearing comments are in the facts. |
| "tuition our kid to Hopkinton or Warner if we pay" (P7.2) | Possible only if the other district agrees: state law lets a parent apply, and Hopkinton's policy JFAB says non-resident students attend only with its board's approval, at tuition charged… |
| Youth sports "right here in Webster" (P13.2) | The town funds only park maintenance ($4,750 in 2025). Leagues that serve the area (baseball and softball, football and cheer, soccer) are run from Penacook, Boscawen and other towns;… |
| Schools "hurt home resale value" (P19.1) | No source measures it for Webster, and NH REALTORS publishes no Webster market report. Nearby medians (January to October 2026): Hopkinton $648,950, Bow $672,500, Boscawen $444,900.… |
| WES may have its own full-time speech therapist and special education teacher, or share staff with Salisbury (P5.1) | **Partly.** WES's 2026-27 handbook lists its own special education teacher and five special education assistants, none marked as shared; its speech-language pathologist and speech… |
| WES's math scores are lower than Hopkinton's; "a few kids skew the numbers" (P7.1) | **Mostly yes, and small numbers matter but don't explain all of it.** In 11 of 14 comparable grade-years from 2022 to 2026 WES's math proficiency was below Hopkinton's, 2 above, 1 equal.… |
| School buses run down dirt roads near the lake (P7.3) | **Some stops are on roads with unpaved sections.** Webster's 2013 road survey lists Mutton Road, Province Road, Manchester Drive and Rumford Drive as entirely unpaved and parts of Pleasant… |
| The bus ride to Penacook is "all the way" (P4.1) | **About an hour for the earliest riders.** Bus 10's first pickup is 6:25 a.m. (60 minutes to MVMS) and Bus 9's 6:32 (58 minutes); riders farther along ride 15 to 53 minutes… |
| There may be late buses or clubs; otherwise parents drive to Penacook at 4:30 (P4.3) | **No late bus.** MVMS says so on its home page, its athletics page and its October 2026 notices. Clubs end at 4:00; some winter basketball practices run to 5:45. WES to MVMS is 11.1 miles,… |
| A yearly homeschool portfolio or testing result is filed with the district (P9.3) | **No longer required.** Since July 1, 2026 New Hampshire requires no declaration, portfolio or evaluation, except when a family wants to use public school classes or activities (library… |
| A parent portal exists (P10.1) | **Yes: Alma** at WES, MVMS and MVHS. No separate app is mentioned in the handbooks (district-family-communication 1–2). |
| A homework club may exist (P10.3) | **None found** at MVMS; after-school "extra help" is listed with a sign-up form. MVHS has Flex Block and supervised academic support (district-student-support 2–3). |
| MVMS may have honors or accelerated math tracks (P16.1) | **One accelerated course reported, no honors tracks.** MVMS reported one Algebra I class in grade 8 (16 students) to the federal government for 2023-24; its 2026-27 competency documents… |
| Robotics and STEM clubs exist (P16.3) | **Yes.** The 2026-27 handbook lists a Robotics Club and a Math Team; this fall the Robotics Club meets Tuesdays for returning members only (district-enrichment-and-advanced-learners 5). |
| WES has 88 children (P4.2) | **Yes for 2024-25 (88); 84 in 2025-26** (site data) (school-programs-after-grade-6 1). |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Webster middle school and homeschool file (`webster-support-and-merrimack-valley-middle.md`, P4.1, P16.1):** Webster's Buses 9 and 10 carry middle and high school students on the same runs; their cleaned times (MVMS arrival 7:30 and 7:25; first pickups 6:32 and 6:25; afternoon departure from MVMS 2:30) are in `raw/high/mvsd-bus-9-webster-hs-ms-route-times.txt` and…
- **Money and governance file (`money-and-governance.md`, P2.2, P11.2, P11.3):** at the October 5, 2026 board meeting a Boscawen resident spoke in support of "potentially consolidating Webster and Salisbury elementary schools" and relocating Learning Center students to the high school because of declining enrollment (Loudon raw `town/Loudon/raw/high/mvsd-board-minutes-2026-10-05.txt`, item 15); that suggests…
- **Loudon's file (`town/Loudon/money-and-governance.md`):** the district's March 2026 local assessments in its table `mvsd_local_tax_assessment_2026_27` have been replaced by higher figures in the district's September 30 and October 28, 2026 revenue reports (table `mvsd_assessments_to_towns_2026_27` here); the "Webster $10.29" 2026 estimate in its table `mvsd_estimated_school_tax_rate_2026` was not yet the final…
- **Boscawen's file (`town/Boscawen/money-and-governance.md`):** its note that the November 2, 2026 minutes were not posted still holds on November 29, 2026 (district-consolidation-history fact 4 here); the October 5, 2026 enrollment report's grade-by-grade WES counts are in town-community-profile fact 4.
- **Webster Elementary and families (agent 1, `webster-elementary-and-families.md`):** the WES 2026-27 handbook (raw/middle/pages/wes-student-family-handbook-2026-27.txt; also in raw/elementary/) has the staff directory with the "shared" asterisks (counselor and nurse not marked shared; the principal is shared with Salisbury), Alma and PickUp Patrol, remote days and the child find notice; WES's home page also links…
- **Merrimack Valley High and the CRTC from Webster (agent 3, `merrimack-valley-high-from-webster.md`):** the MVHS Program of Studies has Honors Algebra I in grade 9 and Geometry H and Algebra II H in grade 10 for the "More Competitive" column, and Algebra I H, Geometry and Algebra II for others (see district-enrichment-and-advanced-learners 3); MVHS uses Alma (district-family-communication 1) and supervised academic…
- **Money and governance (agent 4, `money-and-governance.md`):** the district's out-of-district costs (1% of students, about 5% of the budget; Loudon file `money-and-governance.md`, district-budget-and-cost 15–16) answer part of P5.2 and P5.3; the October 2026 transportation committee note on driver vacancies and a possible request for proposals (Boscawen file `support-and-choices.md`, district-transportation 6)…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.webster-nh.gov (3), drive.google.com (3), sites.google.com (2), education.nh.gov (1), www.revenue.nh.gov (1), webgen1files1.revize.com (1), www.kearsarge.org (1), broadbandmap.fcc.gov (1), nhbroadband.com (1), www.career.com (1), des.nh.gov (1), wes.mvsdpride.org (1), aa.usno.navy.mil (1), mvms.mvsdpride.org (1). **Browser pass, November 29, 2026 (Chrome):** 1 fact added: Kearsarge's policy JFAB on non-resident students (space available and Board approval, decisions at grades 5 and 8, tuition set by the Board, special education costs stay with the home district), which fills the Kearsarge side of the question about tuitioning a Webster child to Warner. Not yet opened: the remaining denied pages (Google Drive and Sites pages, NH DOE and DRA pages, and the town's PDFs); NH DRA's 2026 rate sheet is a PDF that Chrome's viewer can't be read.
