# Andover: Research for Ask NH Education Facts

Cited facts and figures for answering Andover, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Andover's students attend Andover Elementary-Middle School (AEMS, kindergarten to grade 8) in the Andover School District, which is in SAU 46, then Merrimack Valley High School in Penacook (grades 9–12) on tuition, with the Concord Regional Technical Center for career programs; Proctor Academy, a private boarding and day school, is in town.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `aems-day-and-families.md` | School Hours, Dismissal Plans, Snow-Day Options and the 2026-27…; After-School Care at the Hamp House, and Child Care and Head Start…; Public Preschool Programs by District; Kindergarten Registration by District; Kindergarten Day Length by District; Attendance Zones, Feeder Patterns and School Transfers; Which District Is Responsible for a Student; School Buses, Routes and Storm Closings; Storm Alerts, Alma, ParentSquare and Report Cards for Andover Families | 17 | 56 | 4 | 5.1 MB |
| `aems-support-and-choices.md` | AEMS's State Test Results Beside SAU 46 and New London; Why Small Schools' Results Are Hard to Compare; Programs, Extra Help and Homework at AEMS; Phones and Devices at AEMS; Special Education, Related Services and Section 504 at AEMS; The Counselor, the Student Assistance Program and Outside Referrals…; Advanced Learners, Enrichment and World Languages at AEMS; Home Education, EFAs and AEMS; Proctor Academy, EFAs and Private Schools Near Andover | 10 | 66 | 2 | 8.8 MB |
| `merrimack-valley-high-from-andover.md` | The Andover Bus to Merrimack Valley High and the Missing Late Bus; Getting From the Andover Bus to the CRTC; Andover's Agreement With Merrimack Valley, as It Bears on School…; Moving an Andover High Schooler to Another School; Which High School Andover Pays For, and Who Pays Elsewhere; Andover Students at MVHS: the Move, Activities, Courses, Credits and…; Who to Call at MVHS About Algebra, and What Summer School Exists; Scholarships for Andover Seniors; Proctor Academy's Graduation Requirements | 10 | 31 | 4 | 6.7 MB |
| `money-and-governance.md` | The budget and the tax bill; High school tuition against running a K–8; Governance; SAU 46; Pay, volunteers, summer programs, schools and families | 11 | 61 | 8 | 17 MB |
| **Total** | | **48** | **214** | **18** | **38 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.28 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Andover"`): 214 facts, 18 tables, 18 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 25 full, 35 partial.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Andover 157, town Andover 35, district Merrimack Valley 16, sau 46 4, (no place) 2.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 38 MB; each is under 100 MB.
- **Quotes:** 623 of 649 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | The AEMS handbook's nondiscrimination notice sends "any matter dealing with Section 504" to the SAU's assistant superint… (`aems-support-and-choices.md` fact 13) | `raw/middle/docs/aems-middle-school-handbook-2026-27.txt`: every figure in the fact found in the saved copy |
  | The Andover School District budgeted $4,486 in 2026-27 for field trip transportation (the 2025-26 actual was $10,411.50)… (`aems-day-and-families.md` fact 2) | `raw/elementary/andover-board-packet-2026-12-01-budget.txt`: every figure in the fact found in the saved copy |
  | Andover's policy IHBG names the Superintendent, not the AEMS principal, as the person who receives a home education noti… (`aems-support-and-choices.md` fact 4) | `raw/middle/policies/andover-policy-IHBG.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 53 facts have every figure there; 4 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 54 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| AEMS shares its speech and occupational therapists with Penacook (P5.1) | Not supported. Speech and OT are budget lines of "Contracted Services" or "Purchased Services" in Andover's own budget ($91,840 and $46,420 for 2026-27). The sources name no sharing with… |
| The person to call is "at SAU #46" (P5.3) | Partly. Andover has its own Director of Student Services at AEMS, named the special education administrator in the district's 2021 plan, and SAU 46 has a separate Director of Student… |
| Phones are "locked up" during the day (P8.3) | No. The procedure has phones "stored out of sight" and not used at lunch or between classes; they are collected only after repeated violations, and confiscated devices are returned at the… |
| A yearly homeschool "notification letter" goes to the AEMS principal or SAU 46 (P9.3) | Neither is required now. New Hampshire has not required a declaration since July 1, 2026 (library home-education-rules 1–2). Andover's policy IHBG, which predates the change, names the… |
| An EFA changes "our town reporting" (P9.1) | An EFA student is not "home educated" under the state law, and the yearly progress record goes to the scholarship organization (library home-education-rules 4, efa-uses-and-requirements… |
| Proctor gives Andover families "a town-resident break" (P3.2) | Yes, for need-based applicants. The Andover Day Student Grant requires four years of Andover residence and need-based aid; the amount varies and there is no separate application… |
| There is "a gifted program or just extra worksheets" (P3.3) | Neither is described by AEMS. Its Student Services pages list RTI, Title I, special education and Section 504. Policy IKE allows acceleration only "in rare and extreme cases"… |
| Local families use the town library for homework help (P14.2) | The Andover libraries' site lists story times, after-school clubs and a lending library but no homework help or tutoring; the library director also teaches library skills at AEMS… |
| AEMS's scores against SAU 46 and New London (P3.1) | In most grades AEMS's share proficient is below Merrimack Valley's and New London's. AEMS is above Merrimack Valley's in grade 3 (80% math and 73% reading, against 55%) and grade 7 math… |
| Spanish or French before 9th grade (P20.2) | No world language teacher or class appears in AEMS's staff directories, handbooks or annual report. State rules make a middle school language optional… |
| The CRTC teaches "welding or heavy equipment" (P2.1) | **Welding yes, heavy equipment no.** Welding is new for 2026-27 (second year from 2027-28). None of the CRTC's 13 first-year programs is heavy equipment, diesel, agriculture or forestry: a… |
| MVHS provides busing to the CRTC and back (P2.1, P10.2) | **Yes in MVHS's rules, no times posted.** The handbook says students traveling to the CRTC "must use school transportation," and the CRTC says transportation for sending schools is free.… |
| An 8th grade of about 20 is "tiny" next to a "750-kid" high school (P2.2) | **About right.** AEMS had 19 eighth graders in 2024-25 and 20 Andover residents were in grade 8 in 2025-26. MVHS had 742 students in 2024-25, 697 on October 1, 2025 and 713 in its 2026-27… |
| A Colby-Sawyer "Live & Learn Local" scholarship that both MVHS and Proctor day students qualify for (P6.2) | **Yes, with limits.** The college's page lists "Merrimack Valley High School students from Andover" and "Proctor Academy students from Andover." It is the college's program, not a town… |
| Andover seniors get priority or bus help for NHTI classes (P10.1) | **None found.** NHTI's on-campus Early College takes "any N.H. high school student" at half tuition with no application; no source gives Andover or MVHS students priority or a bus… |
| Easy local town scholarships to apply for before May (P10.3) | **No town scholarship fund.** The Town of Andover's 2025 report lists none; the local awards are club and business awards, two named for Andover, and nine awards on MVHS's list have… |
| MVHS "AP or honors" classes against Concord High (P11.1) | **Different labels.** MVHS typically offers 10 AP courses (9 in 2026-27) and a transcript "Honors Designation" in four courses plus honors math; Concord High lists 17 AP courses (15 run in… |
| Open enrollment to another public high school could leave a family paying "the tuition difference" (P11.2) | **No source has a parent paying a difference to a public school.** Andover's tuition agreement assigns the students it pays for to MVHS. For an open enrollment school, state law has the… |
| A late activity bus back to Potter Place (P12.2) | **None.** The Andover route has one afternoon run (first drop-off 3:00, last 4:04) and no stop on its sheets is named Potter Place; the high school budget's late bus line is $0 and… |
| Summer school for a failed Algebra course (P12.3) | **None funded.** The 2026-27 budget lines for high school summer school are $0; the board's alternative credit policy puts the cost of outside credit on the family unless it approves… |
| A Proctor student's credits "transfer cleanly" to MVHS (P16.1) | **No written promise either way.** MVHS records transfer grades as the sending school's transcript shows them and says it is its practice to accept credits from another accredited… |
| High school kids can join "agriculture or 4-H programs around here" (P18.3) | **4-H yes, no Andover club listed; no agriculture class at MVHS.** Merrimack County 4-H takes ages 8-18, but its club list names no Andover area; MVHS lists no agriculture course or FFA… |
| "AEMS only has around 165 kids" (P4.1) | True for AEMS: 165 students in 2024-25 (the site's count; 247 in 2019-20). But the district also pays high school tuition for about 65 students at Merrimack Valley High and for special… |
| The school tax bill "keeps going up" (P4.1) | The local school tax in dollars rose from $3,756,792 (tax year 2023) to $4,724,462 (2024) and $5,022,859 (2025), up 33.7% in two years (**derived**, site data), and the district's estimate… |
| Starting pay "way below the state average" (P8.1) | Below, by a moderate margin: Andover's first step for a bachelor's degree is $42,000, $3,845 (8.4%) under the average of 161 districts and 137 districts pay more (**derived**, 2025-26).… |
| SAU 46 costs fall on residents without children in school (P16.3) | Yes, as a line in the district's budget: the SAU assessment is $209,041 of the 2026-27 budget (2.7%, **derived**), raised with the rest of the local school tax on all taxable property. |
| "Salisbury or Franklin" cost per pupil (P17.2) | Salisbury has no district of its own; its school is part of Merrimack Valley, whose FY2025 figure is $19,767 (K–12). Franklin (K–12) is $23,098; Andover (K–8) is $23,659. DOE says to… |
| One breakdown of town against school taxes (P17.3) | DRA's 2025 report gives dollars for each part: school (local plus state) is 65.1% of the four DRA parts (**derived**). The town report's headline $15.09 adds the fire district's $0.44,… |
| AEMS is K–8 unlike "the other towns in SAU 46" (P18.1) | The other five towns (Boscawen, Loudon, Penacook, Salisbury, Webster) are members of one cooperative district with K–5 schools in each town and grades 6–12 in central schools. Andover is a… |
| Talk of "consolidating grades or closing classrooms" (P18.2) | None found in Andover's minutes, reports or budgets through December 1, 2026. Merrimack Valley's board has begun talking about consolidation, which does not include Andover. |
| An "after-school club at AEMS" with volunteers (P14.1) | The town's after-school program is run by the Boys & Girls Club in the district-owned Hamp House (leased to it through 2035); the district's volunteer policy covers volunteers for the… |
| Library or school summer STEM camps (P16.2) | None found at the library, AEMS or Proctor Academy. |

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: drive.google.com (6), www.andover-nh.gov (3), tinyurl.com (2), andoverbeacon.com (1), www.education.nh.gov (1), docs.google.com (1), sites.google.com (1), www.facebook.com (1), www.revenue.nh.gov (1), scholars.unh.edu (1), andoverrecsports.website.siplay.com (1), www.starhop.com (1). Not yet opened in a browser.
