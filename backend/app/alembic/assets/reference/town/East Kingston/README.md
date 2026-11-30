# East Kingston: Research for Ask NH Education Facts

Cited facts and figures for answering East Kingston, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. East Kingston's students attend East Kingston Elementary School (kindergarten to grade 5) in the East Kingston School District, then the Cooperative Middle School (grades 6–8, in Stratham) and Exeter High School (grades 9–12) in the Exeter Region Cooperative School District, all in SAU 16, with the Seacoast School of Technology in Exeter as the career center.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `east-kingston-elementary-and-families.md` | School Hours, Care, Calendar and Absences; School Buses, Routes and Storm Closings; Child Care and Preschool Near a Town; Public Preschool Programs by District; Kindergarten Entry Age Cutoff by District; Kindergarten Registration by District; Classrooms, Grade Groupings and Staff; Attendance Zones, Feeder Patterns and School Transfers; Counseling, English Learners and Student Support | 21 | 59 | 2 | 19 MB |
| `east-kingston-grades-3-5-and-cms.md` | From East Kingston Elementary to Cooperative Middle School; East Kingston's Buses to CMS and to Charter Schools; Great Bay and Seacoast Charter Schools From East Kingston; Special Education at East Kingston Elementary and the Move to CMS; What Grades 3–5 Use and How They Line Up With Grade 6; Enrichment and Advanced Math at East Kingston Elementary; East Kingston's Home Education and Access Policies; Bullying Reports and Supervision at Cooperative Middle School; CMS Counselors, Psychologists and Social Workers… | 10 | 47 | 8 | 3.6 MB |
| `exeter-high-from-east-kingston.md` | Which High School East Kingston's Students Attend; East Kingston's Share of Exeter High, Advanced Courses and Transfers; Exeter High's Graduation and Plans Beside Nearby High Schools; SST Admission From East Kingston, and Culinary, Welding and…; Late Buses, Team Buses and Drive Times From East Kingston; Phones, Chromebooks and AI Rules at Exeter High; Help, College Planning and Welcome at Exeter High; Sports Eligibility When a Student Transfers to Exeter High; Personal Finance and Money Skills at CMS and Exeter… | 9 | 44 | 5 | 2.4 MB |
| `money-and-governance.md` | Taxes.; The budget.; The cooperative's share.; Question 2 and the recount.; Governance.; Combining schools. | 8 | 62 | 8 | 3.2 MB |
| **Total** | | **48** | **212** | **23** | **28 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.5 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "East Kingston"`): 212 facts, 23 tables, 23 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 39 partial, 21 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district East Kingston 122, district Exeter Region Cooperative 55, town East Kingston 26, sau 16 6.
- **Pending facts:** 14 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 28 MB; each is under 100 MB.
- **Quotes:** 556 of 560 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | The East Kingston School District's special education trust held $311,844 in January 2026, and the March 10, 2026 ballot… (`money-and-governance.md` fact 14) | `raw/money/ek-deliberative-minutes-2026-01-31.txt`: every figure in the fact found in the saved copy |
  | East Kingston Elementary (the East Kingston School District) and Cooperative Middle School (the Exeter Region Cooperativ… (`east-kingston-grades-3-5-and-cms.md` fact 7) | `raw/middle/docs/sau16-child-find-notice.txt`: every figure in the fact found in the saved copy |
  | SAU 16's transportation page tells families with questions about a student's bus route to contact its transportation sta… (`exeter-high-from-east-kingston.md` fact 4) | `raw/high/web/sau16-transportation.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 17 facts have every figure there; 9 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 64 derived facts were skipped.
- **Done in review:** Exeter's note on table `sau16_elementary_enrollment_nov_2026` was wrong (it said each town's column includes tuition students); the report's town columns count residents, and the note now says so.

## Premises checked

| Question says | What the sources show |
|---|---|
| EKES starts at 8:35 a.m., and working parents need care (P1.1) | The start time is right (8:35 a.m.; doors at 8:30; dismissal 3:05). The school itself offers no before- or after-school care in 2026-27: the principal wrote that "no aftercare program will… |
| The preschool is "open to everyone or mostly special ed" (P1.2) | Neither. EKES has no preschool: its page says the preschool program "exists to provide educational support to preschoolers who receive special education services" and that, because of… |
| Delays and snow days are called early enough (P1.3) | No source gives a time. The handbook says delays start the school day at 10:35 a.m. with buses two hours late and are announced by ParentSquare, radio, television and the SAU 16 website;… |
| The kindergarten cutoff "now" (P4.2) | Unchanged in substance: five on or before September 30; a child turning five October 1 to 31 may enter after a no-cost readiness assessment, with class size and resources weighed and the… |
| EKES has one class per grade (P9.3) | Partly wrong. The 2026-27 handbook and staff page show one kindergarten, two grade 1, one grade 2, one grade 3, two grade 4 and one grade 5 teacher. In 2022-23 the school had combined… |
| A resource officer and the building's security (P14.1) | No school resource officer appears in any source: the school's 2024 agreement with the East Kingston Police is a reporting protocol under RSA 193-D. The handbook describes cameras outside,… |
| Screen time in K-2 on iPads or Chromebooks (P14.2) | No source gives any daily time or device model for K-2. The handbook bars K-2 children from AI tools and bans personal devices from the first bell. |
| Families set up "PowerSchool or ParentSquare" (P17.1) | Neither is the portal. Grades (K-5), attendance and schedules are in Infinite Campus, new in 2026-27 (it replaced Alma); ParentSquare carries school and SAU messages; PickUp Patrol handles… |
| "Around 120" children at EKES (P2.1 (agent 4's; used here for P9.3 and P12.3)) | 108 in NH DOE's 2024-25 counts, 119 at the school's January 12, 2026 hearing, and 132 East Kingston children in kindergarten to grade 5 in SAU 16's November 2026 report (counted by town of… |
| A "tiny school of 120 kids" (P3.1) | **About right.** EKES had 108 students in 2024-25 (the site's latest school count); CMS had 945, about 8.8 times as many (**derived**). |
| "Hundreds of kids from six towns" (P3.1) | **Confirmed.** CMS takes the 6th–8th graders of Brentwood, East Kingston, Exeter, Kensington, Newfields and Stratham; East Kingston residents were about 7% of the six towns' 6th graders… |
| The bus to Stratham (P3.3) | **CMS is at 100 Academic Way in Stratham, 8.6 road miles and about 21 minutes from EKES (derived).** Buses unload at 7:00 a.m. SAU 16 posts no CMS route sheets or pickup times; East… |
| "Almost a quarter" of EKES students on IEPs (P5.1) | **Close, but a town figure.** In NH DOE's adequacy aid counts, 25.9% of East Kingston's resident students (all grades, wherever they attend) had an IEP in FY2025 and FY2026 and 28.8% in… |
| Speech, OT and behavioral staff "in-house" (P5.1) | **Partly shown.** EKES's staff listing has a speech and language pathologist, and its 2026-27 handbook lists an occupational therapist and a BCBA who aren't on the website listing. The… |
| Test scores "worth what we're paying" against "lower-spending towns" (P6.3) | **The comparison is possible, the value judgment isn't.** East Kingston's FY2025 elementary cost per pupil was $31,816 (state $23,533). Of 161 elementary-only schools with spring 2026… |
| An "annual homeschool portfolio" (P8.3) | **Out of date.** Since July 1, 2026 no yearly filing is required; East Kingston's IHBG (revised September 14, 2026) asks only for notice to the superintendent when a child is withdrawn or… |
| CMS mixes "kids from six different towns" (P11.2) | **Confirmed** (see P3.1). CMS reported 4 bullying incidents in 2024-25 and 17 in 2023-24 (site data); the counts say what the school reported, not how much bullying happens. |
| "Great Bay or Seacoast Charter" (P14.3) | **Great Bay Charter School is in Exeter (7 Holland Way), 7.3 road miles away; Seacoast Charter School is in Dover (171 Watson Road), 34.5 road miles away (derived).** East Kingston's… |
| Waiting "six months" for a reading evaluation (P17.2) | **Not what the written timelines say.** SAU 16: a written referral from any source starts a 15-business-day decision, then up to 60 days for the evaluation after parent consent. EKES's own… |
| East Kingston kids might go to "Exeter High or Sanborn Regional" (P4.1) | **Exeter High.** East Kingston is one of the cooperative's six towns, and EHS's profile names it. Sanborn Regional High serves Kingston, Newton and Fremont, and its program of studies… |
| East Kingston kids get "priority slots" at SST, or there is a waitlist (P7.1) | **No town priority and no waitlist found.** Students apply online through their own high school, SST looks at attendance, completed coursework and the application's answers, and gives… |
| A late bus runs from Exeter back to East Kingston (P7.2) | **Not found for EHS.** No late or activity bus for the high school appears in its handbook, bus line-up, athletics pages or the cooperative's transportation policy, and the FY27 budget has… |
| Schools "lock up" phones or ask kids to keep them in backpacks (P7.3) | **Backpacks or lockers, powered off.** EHS and CMS both require devices to be off and stored in a locker, backpack or designated area from the first bell to the dismissal bell; no locking… |
| Teachers are "banning" AI or teaching responsible use (P10.3) | **Neither, in the handbook's words.** AI use is allowed only with a teacher's permission, with district-approved tools; the handbook has a guide to responsible use, and a board policy on… |
| A school Chromebook for a ninth grader, with a breakage and home-internet policy (P16.1) | **Chromebook correct; breakage and internet only partly.** Every ninth grader receives a district-owned Chromebook. The only written damage rule is a 1998 policy that students "must pay… |
| Built-in help blocks during the day (P16.3) | **Not as a daily block.** The bell schedule has no help period; help happens in study halls, free periods and lunches (RISE Center, Content Learning Labs, peer tutoring), an advisory on… |
| CMS and EHS teach personal finance and taxes (P20.3) | **EHS yes, CMS only broadly.** EHS offers Personal Finance, Consumer Math (which names taxes), AP Business with Personal Finance and, for the Class of 2030, a required financial literacy… |
| "around 120 kids" at East Kingston Elementary (P2.1) | Roughly right. The district gave 119 students at its January 12, 2026 budget hearing and 109 on January 6, 2025. NH DOE's 2024-25 count in the site's data is 108. |
| A budget "over $4 million" (P2.1) | Right for the FY2027 operating budget article: $4,010,428. That includes $117,135 of grants that raise no taxes; spending without them is $3,893,293. The FY2026 article was $3,705,301. |
| "Every year we vote on warrant articles for maintenance and special ed trusts" (P2.2) | Partly right. Both trust articles were on the March 10, 2026 ballot (up to $50,000 and $25,000, paid from June 30 surplus with no added tax). The March 2024 ballot had the budget, the… |
| "Sudden $65,000 special ed line items mid-year" (P5.2) | Not found. The minutes from June 2025 to November 2026 show no special education transfer or line item of that size. The nearest figure is $64,456 spent on special education transportation… |
| "Over two-thirds of our $15.94 rate" goes to school taxes (P6.1) | Right. Local school $10.76 plus state education $1.02 is 73.9% of $15.94 (**derived**). In 2026 it is $12.27 of $16.92, or 72.5%. |
| A "school board recount this fall" (P12.1) | Not a school board matter. The recount is of ballots on Question 2 (the HB 1300 school tax cap question), requested in writing by 11 East Kingston voters. No school board seat or budget… |
| Combining elementary grades with another SAU 16 town (P2.3) | No study or vote exists. A January 2026 citizen petition for a no-cost study of consolidating the Kensington and East Kingston elementary schools was refused as filed after 5 PM on the… |
| "If open enrollment passes in the Exeter cooperative" (P15.3) | The article was on the March 10, 2026 ballot. It would admit 0 non-resident students and let 0% of the district's own students leave, so it opens no seats to outsiders. Exeter voted 1,472… |
| Separate school taxes to East Kingston and the cooperative (P11.1) | Right. The 2026 local school rate is $5.07 for EKES and $6.19 for the cooperative, each with a state education part. |
| A "Budget Advisory Committee" for East Kingston (P19.2) | It is the cooperative's six-town committee, with one East Kingston seat (term to 2027, listed "Open" in 2025-26). No separate East Kingston school budget committee was found; the three… |

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: drive.google.com (4), kidlogicnh.com (1), www.homes.com (1), www.education.nh.gov (1), my.doe.nh.gov (1), youtu.be (1), www.facebook.com (1), ehs.sau16.org (1), www.sau16.org (1), www.revenue.nh.gov (1), scholars.unh.edu (1). Not yet opened in a browser.
