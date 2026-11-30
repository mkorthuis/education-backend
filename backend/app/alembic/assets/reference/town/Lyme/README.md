# Lyme: Research for Ask NH Education Facts

Cited facts and figures for answering Lyme, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Lyme's students attend Lyme School (kindergarten to grade 8; about 190 students) in the Lyme School District (SAU 76), then choose a high school and the town pays tuition: Hanover High (the Dresden School District), Lebanon High, Thetford Academy and Rivendell Academy in Vermont, or St. Johnsbury Academy (check the approved list and the rules).

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `high-school-choice-from-lyme.md` | How Lyme's High School Choice Works, Where Its Students Are, and the…; What Lyme Pays at Each School, 2026-27 Rates and the Thetford…; Ninth-Grade Readiness, Placement, Applying, Switching and Graduation…; AP, Honors and Robotics at the Five Schools, and Thetford's…; Career and Technical Centers for Lyme's High School Students; Buses to Hanover, Thetford and Rivendell, and Who Gets Students to…; Vermont's Announced Tuition Rates; Vermont Rules for the Vermont Schools New Hampshire Students Attend; High School… | 9 | 72 | 4 | 15 MB |
| `lyme-school-and-families.md` | School Hours, Before- and After-School Care and the Calendar; Classrooms, Grade Groupings and Staff; Kindergarten Day Length by District; Kindergarten Registration by District; Kindergarten Entry Age Cutoff by District; Curriculum, Reading Instruction and Local Tests; Public Preschool Programs by District; School Buses, Routes and Storm Closings; Roads, Sidewalks and Safe Routes Near Schools | 16 | 56 | 3 | 12 MB |
| `lyme-school-support-and-choices.md` | Special Education, Reading Support, 504 Plans and Evaluations at…; Reading Support, Phonics, Spelling, Writing, Math, History and Tests…; Spanish From Kindergarten to Grade 8, and How It Meets the High…; Bullying, Friend-Group Conflict and Behavior Support at Lyme School; The Counselor, Mental Health Referrals, Tutoring Lists and Who Helps…; Class Size, One Class Per Grade, Staff Tenure and School Gatherings…; How Lyme School's State Test Results Compare With Hanover's Schools,…; Lunch Prices, the Free and… | 13 | 76 | 2 | 15 MB |
| `money-and-governance.md` | Where "two-thirds" comes from.; Enrollment is not down the way the question assumes.; The budget against inflation (derived).; Administrators.; Tax rates now.; Default budget. | 12 | 67 | 2 | 23 MB |
| **Total** | | **50** | **271** | **11** | **66 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.2 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Lyme"`): 271 facts, 11 tables, 11 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 39 partial, 21 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Lyme 180, town Lyme 42, (no place) 26, district Dresden 9, district Rivendell 7, vermont Thetford Academy 3, sau 76 2, district Lebanon 2.
- **Pending facts:** 2 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 66 MB; each is under 100 MB.
- **Quotes:** 720 of 739 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Lyme School's Field Trips and Sports page says families get a notice and permission slip before a field trip and that ad… (`lyme-school-support-and-choices.md` fact 1) | `raw/middle/lymeschool-page-field-trips-and-sports.txt`: every figure in the fact found in the saved copy |
  | Lyme's town-run Pond Program ran for three weeks in summer 2025 (June 16 to 20, June 23 to 27 and July 7 to 11), served… (`lyme-school-and-families.md` fact 3) | `raw/elementary/lyme-annual-report-2025-excerpts.txt`: every figure in the fact found in the saved copy |
  | In the FY2027 budget, health insurance for regular education staff rises 15.54%, from $543,631.04 to $628,136.82, and he… (`money-and-governance.md` fact 7) | `raw/money/lyme-school-proposed-budget-fy27.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 41 facts have every figure there; 10 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 54 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| After-school care until 5:30 p.m. exists (P1.2) | Yes, for kindergarten to grade 5. LASP runs 3:00 to 5:30 p.m. Monday to Wednesday and Friday and 2:00 to 5:30 p.m. on Thursday, on days school is in full-day session. The program is… |
| Class sizes are "big" and teachers need help in the room (P1.3) | The handbook says the average class is 17 to 18 students with typically one class per grade. On September 3, 2025 there were 11 classes of 12 to 22 students (derived average 16.8), with… |
| Kindergarten is full-day, and there is a morning bus near Post Pond (P4.1) | Full day, by the school's one posted schedule (8:00 to 3:00, Thursday to 2:00); no half-day option or kindergarten fee is posted. No bus stop on the 2026-27 sheets is named for Post Pond;… |
| Little kids at the far end of the route ride a long time (P4.2) | The longest scheduled morning ride is 53 minutes (Lyme 2, first stop 7:00 a.m., school 7:53) and the longest afternoon ride is 54 minutes (Lyme 2, leaves school 3:06, last stop 4:00). The… |
| PTO involvement needs daytime meetings (P4.3) | Mostly no. The 2026-27 PTO meetings are Monday evenings at 7:00 p.m. with a meeting link, and the PTO's model is small project teams that report to its leaders. Some events and the Four… |
| "The town" posts weight limits on our dirt road in mud season (P5.2) | Partly. The 2026 posting found for Lyme roads came from the State (NHDOT District 2), for East Thetford Road, High Street, Lyme Center Road (Dorchester Road) to the Skiway, and North… |
| Fourth graders spend measurable time on Chromebooks (P9.1) | No minutes are published. All students in K-8 are issued a Chromebook that stays at school; the principal wrote in September 2026 that quality matters more than minutes and that the… |
| Lyme Rec and after-school clubs can be pieced into five-day care (P11.1) | Lyme Rec's after-school programs are sports (the school says "All after school sports for K-8 students in the Town of Lyme are run by the Lyme Recreation Committee"); LASP is the only… |
| Snow-day calls follow Hanover's (P11.2) | Not stated. Lyme's superintendent decides after talking with the road agent, bus company and other districts, and works to decide by 5:30 a.m.; Hanover's SAU 70 decides by 5:45 a.m.… |
| Elementary grades do little outdoor learning (P11.3) | Mixed. Outdoor recess happens above 10 degrees (wind chill), Four Winds natural science runs in kindergarten to grade 4, 4th and 5th graders did maple sugaring in 2026, and 6th to 8th… |
| Lyme School starts at kindergarten, so 3- and 4-year-olds go elsewhere (P15.1) | Right. Lyme School runs no preschool for 3- and 4-year-olds. Lyme Nursery School, 2 miles south of the school, is a licensed non-profit preschool for ages 3 to 5 (mornings, with an… |
| Kindergarten has an exact birthday cutoff, and there are screenings (P15.2) | Cutoff: age 5 on or before September 30. Before fall: a registration visit in May and an orientation (June 24 in 2026); assessments begin in September. No separate pre-fall screening or… |
| Summer camps in Lyme are cheaper than Hanover's (P15.3) | The town's Pond Program charged $150 a week in 2025 ($50 off for extra weeks); its 2026 price was not found. Crossroads Academy (Lyme) runs eight weeks of day programs at 9:00 to 3:30,… |
| Two-thirds of the tax bill goes to the school (P2.1) | Right for the local school tax: $7,752,478 of $11,744,060 in 2025 (66.0%, **derived**); the town's chart says 66%. With the state education tax the school parts are 72.0% (**derived**). |
| "Fewer kids than there used to be" (P2.1) | Not supported over the long run: NH DOE shows fall enrollment up 5.4% from 2000 to 2023 (state average down 23.7%). Lyme Elementary is down from 206 (2016) to 187 (2025) (site data), a… |
| 39 staff became "almost 50" (P2.2) | Not found. The state's staff data in the site show 39.8 FTE in 2017, a high of 44.0 in 2022 and 43.2 in 2026 (**derived** sums). The 2025 annual report lists 25 instructional staff and 5… |
| The budget is growing "twice as fast as inflation" (P7.1) | Mixed (**derived**): 2.5 times the CPI in FY2024 and about twice in FY2025, but below it in FY2022-23; the FY2027 budget (4.83%) is 1.3 times the latest 12-month CPI (3.74%). |
| "Nearly five full-time administrators" (P7.3) | Right: 4.6 FTE in the district's mandatory report (3.45 in 2016), for 187 K-8 students (site data). |
| "Over $3,800 per student" on administration, "more than 10%" (P14.1) | About right on one definition (**derived**): the DOE-25 general administration and school administration lines for FY2025 total $1,006,305, or $3,946 per resident student (255) and 11.4%… |
| A default budget "almost as high as the proposed" (P20.3) | Doesn't apply: the Lyme School District decides its budget at a traditional district meeting and has no default budget. |
| Lyme tax dollars go to Vermont schools (P5.3) | True but small: $341,868 of the $2,127,934 in FY2027 tuition lines is out of state (16.1%, **derived**), and 14 of 90 high school students were at Thetford Academy or St. Johnsbury Academy… |
| "Five different high schools" (P20.2) | Lyme's counselor pages name five schools (library `district-practices` fact 50), but the School Board's policy JBCCA-2 lists written agreements with three (Hanover, St. Johnsbury, Thetford) and Lebanon and Rivendell as schools attended under the state's approval rules; on October 1, 2025 students were at three: Hanover 76, Thetford 11, St. Johnsbury 3. |
| K-8 numbers "keep shrinking" because of zoning (P14.3) | Partly: down 9% since 2016 but up since 2000. A 2026 zoning petition to ease building conversions passed 231 to 206. No source ties enrollment to zoning. |
| Rates against Hanover, Orford and Thetford "right now" (P18.2) | The latest set rates are 2025 (site data); Hanover and Orford revalued in 2025 and Lyme is revaluing in 2026. Thetford (Vermont) could not be retrieved. |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Money and governance (`money-and-governance.md`, agent 4):** the Initial FY27 proposal (raw/elementary/lyme-initial-fy27-budget-proposal.txt) gives an unanticipated $115k of tuition for 6 new high school students in FY26, a food service deficit of $98,441 after moving in-house, legal and insurance costs, loss of Title I (about $21,000), a 6.72% increase in the expense budget and the open-enrollment risk; the…
- **Learning, special education and choices (`lyme-school-support-and-choices.md`, agent 2):** the special education report (raw/elementary/lyme-fy27-special-education-budget-report.txt: Student Support Teams, a response-to-intervention model "usually 6-9 weeks", special education spending from $1,467,936.35 in FY23 to a budgeted $937,450.50 in FY27); the August 21, 2026 newsletter's Spanish note (a world language…
- **High school choice (`high-school-choice-from-lyme.md`, agent 3):** the September 3, 2025 report lists 9-12 students by school (Hanover High 73.5, Thetford Academy 9, St. Johnsbury 2, Hartford vocational 0.5; raw/elementary/lyme-enrollment-and-class-size-2025-26-as-of-2025-09-03.txt); the October 30, 2026 newsletter lists the 8th-grade choice events (Thetford Academy open house November 1, St. Johnsbury Academy…
- **High school choice (agent 3, `high-school-choice-from-lyme.md`):**
- **Money and governance (agent 4, `money-and-governance.md`):**
- **Lyme School's day and families (agent 1, `lyme-school-and-families.md`):**

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: lymeschool.community.diligentoneplatform.com (5), scholars.unh.edu (1), www.sau70.org (1), sites.google.com (1), lymenh.ottosport.ai (1), www.lymenh.gov (1), www.lymenurseryschool.org (1), www.lymeschool.org (1), www.education.nh.gov (1), tax.vermont.gov (1), www.thetfordvt.gov (1). **Done November 29, 2026, in Chrome.** The Diligent portal's policy manual (https://lymeschool.community.diligentoneplatform.com/home/policies/policybook; open a section, then each policy's text at /document/<id>) opened and 10 policies were read: JBCCA-2 High School Placement And Tuition (high-school-tuition-options 19-22), JEB, JH, EEA, EBCD, JJJ, JICK, EFAA, BEDH and BEDG (kindergarten-entry-cutoff 2, district-school-day-and-calendar 4, district-transportation 8-9, district-homeschool-access 3-4, district-conduct-policies 6, district-meals 6, district-board-and-public-input 9-10). The October 20 draft minutes added a draft 10-year contract with Dresden (district-tuition-contracts 6). Corrected: Lyme's written high school agreements number three, not five (policy Appendix A); homeschool-access 3, kindergarten-entry-cutoff 1, district-conduct-policies 2 and district-meals 4 were rewritten because the policies had not been readable. Not read: the written agreements (not posted), Dresden's policy JFAB, the PDFs (scholars.unh.edu, NH DOE tuition reports, agenda attachments, the September 22 minutes), Thetford and Orford tax rates, the Pond Program section (empty on the town's Google Site) and the recreation portal (a login). No video or recording of board meetings was found; the agendas offer a Zoom link.
