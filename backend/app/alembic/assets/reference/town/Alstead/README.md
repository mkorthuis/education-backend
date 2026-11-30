# Alstead: Research for Ask NH Education Facts

Cited facts and figures for answering Alstead, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Alstead's students attend Alstead Primary School (preschool to grade 4) and Vilas (the questions call it Vilas Middle School), then Fall Mountain Regional High School in Langdon, all in the Fall Mountain Regional School District (SAU 60, five towns: Acworth, Alstead, Charlestown, Langdon and Walpole), with the Cheshire Career Center in Keene for career programs.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `alstead-primary-and-families.md` | Pre-K is half-day and the newest hours are old.; Kindergarten comes from three towns.; Nobody is posted at the school before 8:20.; Rides to Alstead Primary are already close to an hour.; The reading specialist is shared, not on site every day.; Alstead Primary and Vilas start together; the high school starts about an hour earlier. | 20 | 62 | 3 | 0.6 MB |
| `fall-mountain-high-from-alstead.md` | The Cheshire Career Center and Fall Mountain's Own Hands-On…; Getting From Alstead to the Cheshire Career Center, and the Late Bus; Graduation Requirements, Life Skills, Career Pathway and College…; STEM Courses, Robotics and Clubs, and What the School Reported for…; AI Policy, Computer Courses and Technology Skills at Fall Mountain…; Homeschooled Students Taking One or Two High School Classes; Counselors, College Planning and Mental Health Support at Fall…; Spring Sports, the Track and Physical Education at Fall… | 12 | 47 | 2 | 0.4 MB |
| `money-and-governance.md` | Taxes (derived from the site's data); 2026-27; Where the bill goes (derived); March 10, 2026; Small schools | 10 | 62 | 9 | 0.7 MB |
| `vilas-support-and-choices.md` | Vilas Middle School's Grades, Staff and Library; From Alstead Primary and the Other Feeder Schools to Vilas; Reading and Math Programs and Extra Help at Vilas; Algebra, Arts, Band and World Languages at Vilas; Special Education at Vilas and Alstead Primary: Moving Up, Therapy…; Counseling and Help at Vilas; After-School Help for Vilas Students; Homeschooled and EFA Students and Vilas: Band, Sports and Paperwork; Chromebooks, Hotspots and Phones at Vilas | 18 | 76 | 5 | 0.5 MB |
| **Total** | | **60** | **247** | **19** | **2.1 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.34 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Alstead"`): 247 facts, 19 tables, 19 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 41 partial, 19 full.
- **Topics:** no new topics flagged by the loader. Proposed by agents: `substitute-teacher-rules` (rule, rules): "What New Hampshire requires to work as a substitute teacher: no state credential for up to 20 consecutive days, and the criminal history records check that applies to substitutes." (new; used once here)
- **Places:** district Fall Mountain Regional 216, town Alstead 21, district Surry Village Charter School 4, (no place) 3.
- **Pending facts:** 3 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 2.1 MB; each is under 100 MB.
- **Quotes:** 564 of 575 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | The district's stated reason for the open enrollment article was to protect its finances: without limits it "could be re… (`money-and-governance.md` fact 2) | `raw/money/minutes/fmrsd-board-minutes-2026-01-07-joint.txt`: every figure in the fact found in the saved copy |
  | Fall Mountain's suicide prevention policy JLDBB requires a district prevention plan reviewed at least every two years, a… (`fall-mountain-high-from-alstead.md` fact 6) | `raw/high/policies/policy-JLDBB.txt`: every figure in the fact found in the saved copy |
  | At Fall Mountain Regional High School the library media teacher wage line fell from $76,119 (FY26 actual) to $40,659.50… (`vilas-support-and-choices.md` fact 9) | `raw/middle/fmrhs-fy28-budget-library-media-lines-2026-11-09.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 36 facts have every figure there; 13 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 71 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| Alstead Primary has 69 students and may serve "preschool" ((brief)) | **Right.** The site's data show 69 in 2024-25: 19 preschoolers and 50 in kindergarten to grade 4. The district's 2026 report lists it as "Grades Pre-k3 - 4." |
| Pre-K may be full-day (P1.1) | **Half-day** in every schedule found (2022-23 and August 2023). No 2026-27 schedule is posted. The district says spots are first-come, first-served and space is limited. |
| Care in town, or a drive to Walpole or Keene (P1.2) | **No school-run care found.** Alstead has one licensed child care listing (a preschool, ages 3 to 5). The nearest licensed program listing school-age children is in Walpole (6.4 miles, 13… |
| The district budget was voted down this spring (P1.3) | **Right.** On March 10, 2026 the operating budget failed 1,083 to 1,377 (Alstead 238 yes, 251 no) and the default budget took effect (Charlestown `money-and-governance.md`). **Kindergarten… |
| Someone at the school before 8:00 (P6.1) | **Not found.** Buses unload at 8:20 or later; the handbook asked families not to arrive before 8:20. Back-road pickups run from 7:08 a.m. (see table `alstead_bus_pickup_times_2026_27`). |
| Free or reduced meals at both schools "without a big deal" (P6.2) | **Meals are not free for all:** an application is due every year, with automatic approval for SNAP, TANF and FDPIR households. District policy says no student is treated differently at the… |
| A reading specialist in the building every day (P8.1) | **No.** One reading specialist is shared by three primary schools (0.6 FTE budgeted at Alstead Primary). |
| The district is "cutting 20 positions" (P9.1) | **About right for the January 2026 proposal:** 20 individual positions are named (derived count); none is a bus driver or transportation job, and one is in the Alstead Attendance Area. |
| Combined routes and hour-long rides (P9.1) | **Rides are already long** (50 to 80 minutes in the morning). The only route consolidation found is Charlestown's, for 2027-28. |
| Three completely different start times (P19.1) | **Partly.** Alstead Primary and Vilas start together (8:30 a.m. on the storm table, derived); the high school starts about an hour earlier (7:20 to 7:25). |
| The Cheshire Career Center teaches heavy equipment or welding (P4.1) | Wrong. Neither is among the CCC's 2026-27 programs. Welding is taught at the high school (Metals, Agricultural Mechanics) and in River Valley Technical Center's Industrial Trades program… |
| The teachers' contract was voted down (P4.2) | Correct. Article 2 failed on March 10, 2026, 1,187 to 1,305 districtwide (Alstead 252 to 239). Talks were still going on October 26, 2026. No source ties the vote to cutting shop or trade… |
| A student spends "half his day" at the tech center (P4.3) | Not stated anywhere for Fall Mountain students. The catalog gives the Cheshire Career Center's Automotive program 4 credits a year and its Construction Trades and Electrical programs 2… |
| The access road and parking lot will "finally" be paved (P9.2) | Not yet. Voters approved a $150,000 engineering study in March 2025, but in March 2026 the reserve change that would have paid for the paving fell short of the two-thirds it needed… |
| Paving will fix the morning drop-off bottleneck (P9.2) | No document says so. The project is described as rebuilding pavement, five drainage culverts and markings; the separate "additional access road" in the 2025 article was not in the 2026… |
| "Nearly 500" students (P14.1) | 479 in 2024-25 in the site's data; 488 in the federal 2023-24 count. Three full-time counselors. |
| The track is "getting" resurfaced (P14.3) | Already done: the March 2026 article passed (Alstead 325 to 148) and the September 14, 2026 facilities report says the track was resurfaced. |
| "Running Start" credits are free (P20.1) | The state program's name is now Early College at Your High School; Fall Mountain's catalog still says Running Start. It says the Community College System currently offers "two free college… |
| Students "just use Chromebooks to type essays" (P20.2) | Partly. The school lists coding, digital design, Microsoft Office, accounting software and IT internship courses and the board adopted an AI policy on December 15, 2025; it reported no… |
| Activities are "mostly sports and FFA" (P11.3) | FFA is part of the school's own career center. The JROTC program also lists Cyber and Drone teams. No robotics or STEM club was found at the high school; the Cheshire Career Center's… |
| Property taxes "went up again" with fewer children in town (P2.1) | Partly right (derived). Alstead's local school tax dollars rose 12.3% for tax year 2025 and 26% since 2014 while resident students fell 28%, but the 2025 tax rate fell 31% because a… |
| The Walpole and Langdon push to leave was "voted down" (P2.2) | Right. March 10, 2026: Walpole's plan lost 580 to 1,929 district-wide (Alstead 75 to 411) and Langdon's 545 to 1,886 (Alstead 105 to 379). Whether it "comes back next March" is not known:… |
| A town tax bill pays for "high school paving and district overhead" (P5.1) | Mostly no for paving. The March 2026 paving articles were written to be tax neutral (paid from reserve funds) and the paving article did not take effect because its companion got 63.61%,… |
| The district is "on a default budget now" and Alstead's Vilas repairs "already approved" may be lost (P5.2) | The default budget is real (the budget failed). But Alstead's $36,500 Vilas repair article is a separate warrant article that passed 389 to 101 and is paid from Alstead's own capital… |
| "Over $24,000 a kid" and high school scores in the bottom half (P5.3) | Mostly right, with a split. The district's average was $24,159 (2024-25), but that mixes elementary ($25,312) and high school ($21,969, below the state high school average of $22,263).… |
| Alstead voted yes on a "$2.25 million local school budget" (P12.1) | Not found. There is no separate Alstead school budget vote: the operating budget was one district-wide article, and Alstead voters were 238 yes to 251 no on it. No source gives $2.25… |
| Enrollment drop might close "Alstead Primary or Sarah Porter" (P12.2) | Closing was discussed, not proposed for Alstead Primary. The board tabled moving Sarah Porter's students to Alstead Primary (March 23, 2026); committee members said closing Sarah Porter… |
| Alstead's say on the board compared with Charlestown and Walpole (P12.3) | Alstead has one of seven seats, as each town does, but every seat is elected by all five towns. Alstead has 13.2% of the high school cost shares and cast 19.9% of the votes on the 2026… |
| A "huge bond for a new roof or boiler in five years" (P13.1) | No bond, roof or boiler replacement for Alstead Primary or Vilas was found in the 2024–2026 warrants, FY27 and FY28 budgets or minutes. FY28 lists a boiler circulator at Alstead Primary… |
| A rule "blocking open enrollment outside Fall Mountain" (P15.1) | Right in effect, but it was a voter-approved warrant article (Article 12, 1,725 to 708; Alstead 343 to 132), not a board rule. It limits residents attending open enrollment schools outside… |
| The teachers' contract was "voted down" (P16.1) | Right. March 10, 2026: 1,187 yes to 1,305 no districtwide (Alstead 252 to 239 yes). Talks were still under way in October 2026 and the draft 2027-28 budget has no raises. No source counts… |
| A "20 position" cut (P16.2) | About right (derived). The January 7, 2026 list adds to 20 positions; one was Alstead's interventionist ($87,000). No document gives a single total. For Alstead the 2027-28 draft cuts a… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Charlestown file `Charlestown/fall-mountain-high.md`:** (1) school-programs-after-grade-6 5's note says the school's dual enrollment count in the federal data was a reserve code; the "Dual Enrollment" file shows the school-level indicator SCH_DUAL_IND as "No" for 2023-24 (raw/high/crdc/dual-enrollment-fmrhs-2023-24.csv), although the school's 2023-24 catalog lists Intro to Psychology and Sociology as "Running…
- **Walpole file `Walpole/fall-mountain-high-from-walpole.md`:** district-student-support 2 says the high school has three full-time counselors; the November 9, 2026 budget shows the same three lines (district-student-support 1 here). Its district-technology-and-phones 2 and this file's EHAG fact (district-technology-and-phones 1) fit together: the 2026 technology report names the AI policy.

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: drive.google.com (8), www.sau60.org (3), docs.google.com (2), sites.google.com (2), www.alsteadnh.org (2), www.facebook.com (2), 632b4d2a-289a-4bfd-a518-d62759e2a69c.filesusr.com (1), fmrhs.sau60.org (1), www.fallmountainathletics.org (1), sau60nh.sites.thrillshare.com (1), vms.sau60.org (1). Not yet opened in a browser.
