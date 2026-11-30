# Colebrook: Research for Ask NH Education Facts

Cited facts and figures for answering Colebrook, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 5 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Colebrook's students attend the Colebrook Academy and Elementary School (CAES, kindergarten to grade 12, about 190 elementary and 100 high school students) in the Colebrook School District (SAU 7), with the North Point career and technical programs and the Canaan Career Center in Vermont; Columbia and Stewartstown send students on area agreements. No nearby town is researched yet.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `career-and-after-graduation.md` | 8 fact topics, 79 facts and 6 number tables.; Best sources; The Program of Studies is older than the board reports. | 8 | 81 | 6 | 15 MB |
| `colebrook-academy.md` | Colebrook Academy: AP, Early College, Online Courses, Independent…; Colebrook Academy Graduates: College Plans, College Credit and Where…; Counseling, College Planning, FAFSA and Scholarships at Colebrook…; Colebrook Academy Sports: Teams, NHIAA Division, Co-ops and Away Games; Civics, U.S. History, Personal Finance and Science Labs at Colebrook…; Computers and Technology Courses at Colebrook Academy; Colebrook Academy's Building: The 2019 Closure, the 2024…; Student Driving at Colebrook Academy: Parking Rules… | 8 | 69 | 4 | 32 MB |
| `colebrook-elementary-and-families.md` | Colebrook Academy and Elementary School's Day, Delays, Calendar and…; Colebrook's Buses, Routes and Ride Rules; Pre-K at Colebrook Academy and Elementary School; Kindergarten Day Length by District; Classrooms, Grade Groupings and Staff; School Meals, Prices and Applications; Fees and Costs Families May Pay; PE, Outdoor Learning, Skiing and School Sports; Devices, Technology Rules and Phones | 15 | 65 | 2 | 6.3 MB |
| `colebrook-support-and-choices.md` | Colebrook Academy and Elementary School's Grades, Grade Sizes and…; How Colebrook Supports and Tests Reading and Math, Including Title I; Colebrook's Reading and Math Results Compared and Over Time; Special Education Staff, Speech Services, Placements and Who to Call…; Counseling, Social-Emotional Help and Student Support at Colebrook; Bullying, Vaping and Conduct Rules at Colebrook; Home-Schooled and EFA Students' Access to Colebrook's Classes and…; Clubs, Music, STEM and Enrichment for Colebrook's Younger… | 11 | 103 | 5 | 0.8 MB |
| `money-and-governance.md` | Budget and taxes.; Where the money goes.; Area agreements.; SAU 7 and sharing.; Tax cap.; Capital savings.; Meetings and voting. | 10 | 71 | 12 | 15 MB |
| **Total** | | **52** | **389** | **29** | **69 MB** |

`brief.md` is the brief the research agents worked from. 5 agents (Sonnet) used about 3.41 million tokens.

## Checks

- **Parser:** all 5 files pass the backend's parser (`tools/check_mine.sh "Colebrook"`): 389 facts, 29 tables, 29 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 39 partial, 21 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Colebrook 319, sau 7 33, town Colebrook 19, (no place) 6, town Berlin 6, vermont Canaan Memorial High School 3.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 5 total 69 MB; each is under 100 MB.
- **Quotes:** 1019 of 1035 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | In fall 2025 the CAES principal reported that 61.5% of students tested with STAR Reading (grades 2 to 10) scored at or a… (`colebrook-support-and-choices.md` fact 6) | `raw/middle/colebrook-board-packet-2025-10-07-principal-report-star.txt`: every figure in the fact found in the saved copy |
  | The district's 2023 Q&A counted 126 high school students in the old Academy the year it closed and 124 in the 2022-23 sc… (`colebrook-academy.md` fact 2) | `raw/high/building/building-project-q-and-a.txt`: every figure in the fact found in the saved copy |
  | Colebrook's proposed 2026-27 budget said it had two out-of-district special education placements, one new in 2025-26, an… (`colebrook-support-and-choices.md` fact 9) | `raw/middle/annual-report-2025-budget-explanations-transcribed-from-images.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 56 facts have every figure there; 13 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 56 derived facts were skipped.
- **Included, names removed (November 30, 2026):** a family's bullying appeal against the district, with both sides' accounts (district-conduct-policies 12-14 of `colebrook-support-and-choices.md`); the raw copy has no family, attorney or student names.

## Premises checked

| Question says | What the sources show |
|---|---|
| A parent can drop off early before a 7:00 shift (P1.1) | Not at CAES. Students who are not eating breakfast or riding a bus "should not arrive at school prior to 7:50"; breakfast is served 7:35 to 7:50 (district-school-day-and-calendar 1). No… |
| A two-hour delay means school starts at 9:50 (P1.2) | Yes. CAES's Delays and Closings page says the school day "will start at 9:50 instead of 7:50" (district-school-day-and-calendar 4). The handbook's bell schedule says to "follow regular… |
| There may be public pre-K (P1.3) | Yes, in part. CAES enrolls pre-K children (14 on October 6, 2026) and has a pre-K teacher; the SAU 7 procedure calls its pre-K "half-day, morning" (district-preschool 1-2). Eligibility and… |
| The school still sends weekend food backpacks (P3.2) | Yes, run by North Country Missions, not the school; it is active in four area schools including CAES in 2026-27 and is open to students eligible for free or reduced-price lunch… |
| Winter PE needs ski gear (P3.3) | Not found. No CAES document describes a ski program or required gear; skis appear only in the bus rule on large objects (district-pe-outdoor-and-athletics 1; district-transportation 6). |
| Boys ride almost an hour each way (P7.1) | Can't be checked. No ride time or route sheet is published (district-transportation 2, 7). The 2025-26 annual report lists three contracted routes of 45 to 64 miles a day (table… |
| The calendar differs from Concord's (P11.1) | Only in part. The Holiday Recess (December 23 to January 1), Winter Recess (February 22 to 26, 2027) and Spring Recess (April 26 to 30, 2027) have the same dates as Concord's… |
| Kindergarten is full day and free (P11.2) | No fee is listed for resident kindergartners (district-fees 2), and the bell schedule gives kindergarten a lunch period and the school's regular dismissal (kindergarten-day-length 1); the… |
| A policy on sick days and family trips comes before truancy letters (P11.3) | Yes. The handbook caps approved pre-planned family vacations at 5 days a year; SAU 7's policy JH has no such cap (district-school-day-and-calendar 14-15). A letter goes to parents when a… |
| Buildings are locked down during the day (P13.3) | Can't be confirmed. Policy ECA says classroom doors and windows are locked when a teacher leaves and buildings are locked after the last activity; visitors must sign in at the office.… |
| The nurse has local programs for glasses or dental checks (P18.2) | Dental: yes, a school-based dental program started in fall 2026 (district-student-support 3-4). Glasses: no program found; the school nurses do vision and hearing screenings… |
| The school sends a Chromebook home (P18.3) | Not stated. Policy JICL-R allows district laptops off school grounds only with an approved "Request Form for use of School Equipment"; no loan or hotspot program for families is described… |
| Title I help may "pull him out of fun stuff like gym or art" (P3.1) | **Partly.** Title I at Colebrook Elementary is a targeted assistance program, and its plan calls the help "a pull out program" during "RtI time" plus some in-class support… |
| Colebrook "youth sports" and a "middle school band" are open to EFA children (P6.1) | **Partly.** School teams and classes follow Policy JJJ (same terms and fees for home-educated students, written request to the principal). Young children's leagues are run by the town's… |
| The oldest would return "for 7th grade" at CAES (P6.2) | **Consistent.** Grade 7 is taught at CAES, in the same school as preschool to grade 6 (district-classrooms-and-staff 1). |
| The legislature "brings back strict income caps next year" (P6.3) | **Not current law.** New Hampshire removed the household income limit on June 10, 2025; 2026 bills to hold the cap at 10,000 or to end the priority groups did not pass (library… |
| The school has "a full-time speech therapist" or sees children "on a screen" (P8.1) | **Neither is documented.** The district says it no longer has a speech pathologist as an employee, uses speech assistants and contracts out the pathologist services; no source says whether… |
| Out-of-district placement and "who to call" (P8.2, P8.3) | **Placement exists; contact documented.** Two out-of-district placements in 2025-26; call the school's special educator or the SAU 7 Director of Student Services… |
| Reading scores are "pretty low on Niche" (P10.1) | **Not confirmed.** The Niche page returned HTTP 403 and was not read. In 2026 the school's reading proficiency (55%) equalled the state's; math (22% against 44%) is where it is low.… |
| A small grade may be too small for a "peer group" (P10.2) | **Sizes found.** Grade 3 had 15 to 17 students in 2025-26 and 2026-27 (table colebrook_enrollment_by_grade_2025_2026). Whether a child finds friends is not measurable. |
| There is a "middle school wing" with bullying and vaping (P13.2) | **Setting confirmed, counts not.** Grades 7 and 8 are in the same school as preschool to grade 6 (the sources describe a "Middle School" for grades 7 to 8 but no wing). Bullying and… |
| Standards differ from an out-of-state district's (P15.1) | **Not shown by local sources.** Colebrook names "the state's College and Career Ready Standards" and grades by competencies on a 4-point scale; comparing standards across states is in the… |
| Elementary after-school clubs, robotics or STEM may be missing ("mostly just sports") (P15.2) | **Partly.** Sports are not the whole list (Appalachian Mountain Club days, drama, music, Family Math Night, a summer camp), but no robotics, coding or STEM club below high school was found… |
| A transfer may be covered like a military family's (P15.3) | **Probably not.** SAU 7's military policy (JFAM) lists the Army, Navy, Air Force, Marine Corps, Space Force, Coast Guard, National Guard and reserves, and the library says the state… |
| A "plain-English breakdown" of five years of scores exists (P19.3) | **Not found as a district posting.** The district's reports give a few figures that differ slightly from the state file; this file's table is built from NH DOE's data in the site's… |
| Children may need to move south "by the time our kids hit middle school" (P20.1) | **The school runs through grade 8,** so there is no change of school at grade 6 or 7 (library research-school-transitions 1-3 describes studies of moves to separate middle schools). |
| There are outdoor and ski programs (P20.2) | **Confirmed.** A Bretton Woods ski program, Appalachian Mountain Club days, WYLD wilderness days and a town Nordic program (district-pe-outdoor-and-athletics 1-3;… |
| The school budget "is going up every year" (P2.2) | Partly. Total appropriations rose 7.77% in 2024-25 and fell 2.19% (2025-26) and 0.01% (2026-27) (**derived**); the school tax rate went up in 2026 ($1.86 for the school part) because state… |
| "That new school tax cap everyone voted on"; the "March school budget" capped automatically (P4.2) | The vote is right (Question 2, November 3, 2026; Colebrook 68.2% yes, unofficial). The cap starts with the fiscal year 2028 budget voted in March 2027, not the March 2026 budget, and the… |
| Colebrook taxpayers pay to keep three schools open (P4.3) | Not as described. Each of the five SAU 7 districts funds its own school or none; Colebrook funds Colebrook Academy and Elementary School and 45.47% ($628,953) of the SAU 7 office, and… |
| A "Connecticut River Collaborative" is talking about closing Colebrook Academy or merging with another town (P14.1) | It existed as the 2017-2021 interstate study with Canaan, Vermont; it disbanded in 2022 and is not named in 2025-26 documents. Colebrook Academy's building closed about 2019 and its… |
| There is no long-term savings plan for roofs and boilers (P14.2) | Not right. Colebrook holds a capital reserve ($407,071) and a building trust ($163,900) at June 30, 2025 and has a capital project schedule (roofs 2029-2032, boilers 2035-2040); the funds… |
| Teachers leave after a couple of years (P17.2) | Not shown. No turnover figure or exit reasons were found; departures (six professional staff in 2025) and a teacher pay level of 76.7% of the state average (**derived**) are documented. |
| Columbia and Stewartstown send students "on area agreements" (P19.2) | Columbia: yes, an AREA agreement under RSA 195-A for 2026-2036. Stewartstown: a separate arrangement for its high school students at the standard tuition rate; no area agreement text found. |
| A renter may not be able to attend or vote (P18.1) | Renters may attend, and may vote if registered in Colebrook (domicile, not ownership, counts). A new resident said in April 2026 she was told she could not register at the annual meeting… |
| Per-pupil spending "looks super high" and the share of tax is unclear (P4.1, P19.1) | The district's own cost-to-educate figure ($29,625) and the DOE figure ($23,006 for 2023-24) differ; the school share of the tax rate was 43.1% (2025) and 47.7% (2026) (**derived**). |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Colebrook Academy (agent 3, `colebrook-academy.md`):** the 2024 Program of Studies (undated, PDF created 2024-09-04), SAU 7 policies IK, IHBH, IKF and LEB, and the annual report's counseling page (class of 2025: 27 graduates; 34% four-year college, 14% two-year or vocational college, 49% workforce or undecided and 3% military; 28 students in Early College; five students finished AP courses independently) bear on…
- **Money and governance (agent 5, `money-and-governance.md`):** the Region 1 agreement's tuition formula (district-tuition-contracts 6, table colebrook_north_point_cte_tuition_rates), the CTE position changes (cte-center-programs 31), the Tillotson-funded consultant study, HB 1300 and HB 564 in the superintendent's August 2026 report, and the Perkins grant ($20,889.56, public hearing September 15, 2026) are in the…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: drive.google.com (3), csd.sau7.org (3), sau7.org (3), k08796.site.kiwanis.org (2), www.facebook.com (2), ireport.education.nh.gov (2), www.canaanschools.org (1), essexnorth19vt.sites.thrillshare.com (1), content.myconnectsuite.com (1), dmv.nh.gov (1), www.education.nh.gov (1), e-district.org (1), indianstream.org (1), colebrooknh.org (1). **Done November 29, 2026, in Chrome.** Read: the Kiwanis Club of Colebrook's site (its High School Outreach Program, career-and-after-graduation district-volunteers-and-partners 6, and its scholarship committee and posted forms, town-family-help 6; the Vickie Bunnell scholarship's sponsor is the club), the NH DMV's driver education rules and school list (colebrook-academy high-school-student-parking 4-5: no driving school in Colebrook), SAU 7's Curriculum page (colebrook-support-and-choices district-curriculum-and-assessment 20), the state health department's North Country Education Services page (confirms the program name behind the WYLD days), and the Recreation Department's and Public Library's Weebly sites (no new facts). Not read: the Google Drive profiles and Drive files (sign-ins), the NH DOE letter (a PDF), career.com (a "Human Check" box, skipped), the iReport profile (script-drawn), Niche (no page at the address), Facebook and the Chamber's Nordic listing.
