# Sandwich: Research for Ask NH Education Facts

Cited facts and figures for answering Sandwich, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Sandwich's students attend Sandwich Central School in Center Sandwich (kindergarten to grade 6; the questions say around 80 children) in the Inter-Lakes Cooperative School District (SAU 2, with Meredith and Center Harbor), then Inter-Lakes Middle/High School (grades 7–12) in Meredith, with the Huot Technical Center in Laconia for career programs.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `inter-lakes-middle-high-from-sandwich.md` | The Huot Center's Place in an Inter-Lakes Student's Day; Apprenticeships a Senior Could Start in the Electrical and Carpentry…; What Trades Pay in Carroll County's Wage Area; What Inter-Lakes High Graduates Report Doing After Graduation, 2021…; World Languages, Arts, Theater, Computer and Trade Classes at ILMHS; Early College, the Block Schedule and Absences, AP Courses and a…; Soccer, the Math Team and Getting There for a Home-Educated Sandwich…; Class Size Rules, Sandwich's Share of the School and What Is… | 12 | 40 | 3 | 8.6 MB |
| `money-and-governance.md` | The "$10" and the "12%"; Why the state part dipped while the local part rose; Enrollment; Fair share; Closing Sandwich Central; Budget; Exemptions; Meetings | 12 | 52 | 6 | 27 MB |
| `sandwich-buses-and-the-school-day.md` | After-School Rules, Absences, Delay Days and the Drive for Sandwich…; The Sandwich Buses and the Shuttle to Meredith, 2026-27; Getting From Sandwich to the Huot Technical Center; The Move From Sandwich Central's Grade 6 to Grade 7 in Meredith; Breakfast at Sandwich Central; Kindergarten Day Length by District; Sandwich Children's Center, School-Age Care and the Nearest Other…; Sandwich Parks and Recreation and Programs Around the School Day; Sandwich's Winter Plowing, Mud Season and Roads Without Winter… | 11 | 38 | 3 | 6.6 MB |
| `sandwich-central-and-families.md` | Public Preschool Programs by District; Child Care and Preschool Near a Town; Classrooms, Grade Groupings and Staff; Attendance Zones, Feeder Patterns and School Transfers; Curriculum, Reading Instruction and Local Tests; Comparing a District's Schools: Scores, Growth and Student Needs; Special Education Services in the District; Middle and High School Programs a District's Students Attend; Counseling, English Learners and Student Support | 17 | 77 | 4 | 10 MB |
| **Total** | | **52** | **207** | **16** | **53 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.23 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Sandwich"`): 207 facts, 16 tables, 16 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 27 full, 33 partial.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Inter-Lakes Cooperative 135, town Sandwich 65, (no place) 5, town Conway 1, town Laconia 1.
- **Pending facts:** 2 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 53 MB; each is under 100 MB.
- **Quotes:** 551 of 582 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Sandwich's veterans' credits, deducted directly from the tax bill, are $750 for the standard veterans' credit and the al… (`money-and-governance.md` fact 3) | `raw/money/sandwichnh-exemptions-veterans.txt`: every figure in the fact found in the saved copy |
  | The 5 Days of Sandwich is a weekday summer day camp, 9 a.m. to 3 p.m., run by the Sandwich Conservation Commission and t… (`sandwich-central-and-families.md` fact 1) | `raw/elementary/5-days-of-sandwich-packet-2026.txt`: every figure in the fact found in the saved copy |
  | Sandwich's own annual town meeting has two sessions, an official ballot on Tuesday, March 10, 2026 (10 a.m. to 7 p.m.) a… (`money-and-governance.md` fact 1) | `raw/money/sandwich-town-report-2025-excerpts.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 31 facts have every figure there; 6 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 66 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| The local school part of the bill "jumped 12%" (P2.1, P9.1) | Correct as the rate: Sandwich's local school rate went from $4.57 to $5.13 per $1,000 (12%) for 2026. The local school and state education parts together rose 8.4% and the total rate 8.1%… |
| "Enrollment keeps shrinking" (P2.1) | Mixed. The district's October count fell from 1,031 (2017) to 896 (2025) and 840 in K-12 in November 2026. Sandwich's resident students were 143 in 2026 against 126 in 2014 in the site's… |
| "$10 per thousand this December" (P5.1) | Correct. The 2026 rate was set at $10.00; bills were mailed November 13 and are due December 15, 2026. |
| The state education tax "dipped a little" (P9.1) | Correct. Sandwich's state education rate fell from $1.13 to $1.05 (7%) and its FY2027 statewide education tax estimate is $857,400 against $917,918. |
| Sandwich pays more than its fair share because land values rose around Squam (P2.2) | Not supported by the cooperative's numbers. Sandwich's apportionment per student is within 0.1% of Meredith's, its share of the district's equalized value fell from 13.78% to 13.37%… |
| Talk of closing Sandwich Central (P6.1) | One mention found: a Meredith resident's question on March 4, 2026 about a single elementary school, answered that the idea had been considered before and the community had preferred to… |
| Much of the March budget is "fixed teacher contracts" (P9.2) | Teachers' salary lines are $9,815,678 (26.3%) and salaries and benefits together 69.7% (derived), but the district's documents don't label any line fixed or changeable. The teachers'… |
| A per-student cost for Sandwich Central compared with Inter-Lakes Elementary (P9.3) | Not published by school in any source found. Inter-Lakes' budget is by function for the whole district, and the state's cost per pupil is by district. |
| "Town-level school meetings" are in Meredith (P17.3) | Partly. The budget meeting is in Meredith; Sandwich voters elect the district's officers at Sandwich Town Hall on town election day. Sandwich's own town meeting is held at Sandwich Central… |
| The building is at risk "below 60" (P19.3) | No source names a 60-student threshold. The district's table shows Sandwich Central at 60 in October 2012 and 62 in 2007 and 2020; the cooperative owns the building and the cost is shared… |
| "Public pre-K at Sandwich Central" (P1.1) | None. The district's November 2026 enrollment report counts 0 preschool children at Sandwich Central and 29 at Inter-Lakes Elementary, where the half-day preschool meets and parents drive… |
| "Stuck driving to Meredith or Tamworth" (P1.1) | Not for private care: Sandwich Children's Center, 0.3 miles from the school, has a preschool classroom for ages 3 to 5 (town-child-care 1-3). The Tamworth Preschool and Children's Center… |
| "Around 80 kids" and a combined classroom (P1.2) | The site shows 85 (October 2024) and 80 (October 2025); the district's November 2026 count is 76. Combined classes: yes. Kindergarten and grade 1 together (16), grades 2 and 3 together in… |
| Reading and math scores "strong" (P5.2) | Above the state on the 2026 tests (64% proficient in reading and 62% in math, against 55% and 44%), but on 45 to 50 students, and growth in reading was below the state's in 2026 (44… |
| Retired teachers as volunteers (P5.3) | No volunteer tutoring or retired-teacher program is described. Parent chaperones need background checks, ParentSquare lists volunteer sign-ups and a nearby child care center seeks… |
| "The honest parent word" on special education and speech (P6.2) | The sources give staffing and process, not parents' experience. SCS has two special education teachers, three paraeducators and a speech-language pathologist it shares with Inter-Lakes… |
| Hands-on outdoor or farm-to-school learning (P7.1) | Outdoor and hands-on work is documented (all-season recess, Hawk Watch, a Cold River stream study, trout release, planting, ski programs). No farm-to-school program or school garden… |
| A tiny school means "fewer counselors and specialists" (P8.1) | Fewer in number, yes: the handbook says a part-time counselor, and federal data show 0 to 0.3 FTE of counselor against 1 to 1.8 at Inter-Lakes Elementary; for 2026-27 the school has a new… |
| Who to ask quietly about boots, lunches and field trips (P8.2) | No school fund or fee help is described. The counselor can be reached through the office, meal-balance notices carry the district Outreach counselor's contact, and the town has the… |
| A summer program right in Sandwich (P8.3) | Yes, several: the 5 Days of Sandwich day camp (July, ages 7 to 10+, $75 a week), Sandwich Children's Center's summer program, town swim lessons and Old Home Week, and the library's Summer… |
| A certified reading specialist on site every day, or shared with Meredith (P14.1) | The district's reports refer to "the school Reading Specialist" at Sandwich Central, but no one with that title is on the school's staff lists and no schedule is published; "certified" is… |
| An IEP set up in SAU 2 "without having to fight" (P14.2) | Not measurable from published records (district-special-education-services 8). |
| Reading support in grade 7 (P14.3) | Inter-Lakes Middle/High reports a reading specialist, a full-time reading intervention paraeducator and Orton-Gillingham-trained special educators working with grade 7 and 8 teachers… |
| How many families qualify for free or reduced lunch (P16.1) | The site counts students, not families: 7 of 80 (8.8%, derived) in 2025-26, down from 29.0% in 2012; the state hides small groups (district-meals 3-4). |
| Internet for homework in "dead zones up toward Whiteface" (P16.3) | NH Broadband says its fiber is live in Sandwich and the town's 2023 page says all but two roads were served; no road list, cell coverage or district hotspot lending was found… |
| Teacher turnover at Sandwich Central (P20.1) | No turnover rate is published. Of 18 people on the 2025-26 staff list, 15 are on the 2026-27 directory; the district said in August 2026 it was fully staffed for classroom teaching… |

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.interlakes.org (10), scs.interlakes.org (2), oplc.nh.gov (1), www.nhes.nh.gov (1), www.revenue.nh.gov (1), cms6.revize.com (1), sau2k12nhus.finalsite.com (1), www.dot.nh.gov (1), www.sandwichnh.org (1). Chrome pass, December 5, 2026 (one Sonnet agent for Stoddard, Westmoreland, Salisbury, Danbury and Sandwich): 10 facts added. interlakes.org opens in Chrome and its PDF links redirect to a finalsite file host that allows a plain download. Read: policies DJB, DJD, GBCD, JH and EEAG; the 2026-27 state funding disclosure; the Strategic Growth Goals (a preschool feasibility study and a facility master plan with a March 2029 warrant article; it names no school closing or merger); the ILMHS theater page; and iPlatform's count of 78 at Sandwich Central. The route-sheet PDFs were not re-read.
