# Unity: Research for Ask NH Education Facts

Cited facts and figures for answering Unity, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 5 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Unity has its own district: Unity Elementary School (UES), preschool to grade 8 (about 86 students), on the 2nd NH Turnpike. Until July 1, 2026 it shared SAU 6 with Claremont; it is now its own SAU, SAU 109, with a new superintendent's office and its own school board. Unity runs no high school: families choose among Stevens High (Claremont, with the Sugar River Valley Regional Technical Center), Newport, Sunapee and Fall Mountain Regional, and the school board has been working on a cap on the tuition it pays.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `money-and-governance.md` | School Budget, Costs and Pay; School Taxes and State Aid; Sharing an SAU: Seats, Votes and Costs; School Board Meetings and Public Input; School Buildings, Repairs and Capital Funds; School Buses, Routes and Storm Closings; Population, Income and School-Age Children; Consolidation and Cooperative District Studies | 8 | 64 | 5 | 0.4 MB |
| `unity-elementary-and-families.md` | Public Preschool Programs by District; Kindergarten Day Length by District; Kindergarten Entry Age Cutoff by District; Special Education Services in the District; Curriculum, Reading Instruction and Local Tests; Classrooms, Grade Groupings and Staff; School Hours, Care, Calendar and Absences; School Buses, Routes and Storm Closings; Cameras, Audio Recording and Radios on School Buses: New Hampshire… | 17 | 54 | 2 | 0.5 MB |
| `unity-elementary-support-and-choices.md` | Enrichment and Advanced Learners at Unity Elementary; Tests, Curriculum Work and Extra Help at Unity Elementary; Unity Elementary's Improvement Status and Test Results; Unity's Goals and the Data the Board Wants; Why Small Schools' Results Are Hard to Compare; Staffing, Hiring and the Student-Teacher Ratio at Unity Elementary; Special Education at Unity Elementary; The School Counselor and Other Support Staff at Unity Elementary; Bullying and Conduct at Unity Elementary | 12 | 48 | 2 | 2.2 MB |
| `unity-high-school-tuition-and-choice.md` | Unity's Tuition Policy JFAB, the Draft Cap and the Contracts With…; Unity's High School Choices, Rates and Counts; How the Tuition Cap Reached the Public, and Who Decides; What Unity Has Paid for High School Tuition; Towns Without Their Own High School (Tuition and Contracts) | 5 | 36 | 3 | 0.9 MB |
| `unity-high-schools-from-unity.md` | Who Runs Buses to the High Schools Unity Students Attend; State Rules on Enrolling in and Paying for Career and Technical…; How Unity Students Reach the Tech Center Programs; Moving From Unity Elementary Into a High School, and Early Access to…; Honors Math and Science and World Languages at the Four High Schools; English Learner Support at the High Schools; 504 Plans When a Student Moves From Unity to a High School; Credits for a Homeschooled Student Entering Public High School; How a Unity Student Is Admitted… | 10 | 52 | 4 | 0.3 MB |
| **Total** | | **52** | **254** | **16** | **4.2 MB** |

`brief.md` is the brief the research agents worked from. 5 agents (Sonnet) used about 2.77 million tokens.

## Checks

- **Parser:** all 5 files pass the backend's parser (`tools/check_mine.sh "Unity"`): 254 facts, 16 tables, 16 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 42 partial, 18 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Unity 194, district Claremont 11, town Unity 11, (no place) 10, district Newport 9, district Fall Mountain Regional 7, district Sunapee 6, sau 109 5, district Croydon 1.
- **Pending facts:** 99 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 5 total 4.2 MB; each is under 100 MB.
- **Quotes:** 626 of 652 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Unity Elementary School's McKinney-Vento page, prepared October 26, 2026, says children and youth in unstable housing ma… (`unity-elementary-and-families.md` fact 2) | `raw/elementary/website/sau109-mckinney-vento.txt`: every figure in the fact found in the saved copy |
  | The draft minutes of October 14, 2026 record the superintendent describing the ballot question as capping education budg… (`money-and-governance.md` fact 13) | `raw/money/usb-minutes-2026-10-14-draft-transcribed-from-image.txt`: every figure in the fact found in the saved copy |
  | At the March 14, 2026 annual meeting Unity Elementary's principal said the special education budget rose $82,000, partly… (`unity-elementary-support-and-choices.md` fact 3) | `raw/support/board/annual-school-meeting-minutes-2026-03-14.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 38 facts have every figure there; 14 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 53 derived facts were skipped.
- **Unmatched figures (main session):** figures of four or more digits that the script could not find in the cited copy were searched for in the town's other raw copies; the ones that stayed unmatched were traced by hand and none was wrong: in `money-and-governance.md` and `unity-elementary-support-and-choices.md`, amounts the minutes print in thousands ($549 K, $54 K, $77 K, $37 K and $115 K) and the reserves' exact balances ($216,789.72 and $120,364.02, stated as $216,790 and $120,364). Percentages and rates under four digits were not checked.

## Premises checked

| Question says | What the sources show |
|---|---|
| Unity Elementary 'only has around 85 kids' (P3.1) | The state's count for 2024-25 is 86, but that is the school building. The district's own counts for 2025-26 were 102 to 108 including pre-K, and 110 in September 2026, and the budget also… |
| The school tax 'keeps creeping up' (P3.1) | Not every year. The total tax rate fell from $29.96 in 2023 to $17.43 in 2024 as the assessed value rose 81%, then the school rate (local plus state) rose from $9.96 to $11.69 in 2025… |
| The town votes on 'the proposed tuition cap' (P3.2) | The district's papers describe the cap as proposed language in policy JFAB, a board policy under discussion on December 9, 2026 with 'No decision has been made'; the 2026 school warrant… |
| 'In SAU 6 with Claremont' (P3.3) | Unity left SAU 6 on July 1, 2026 and is SAU 109; it paid 7.78% ($193,655) of SAU 6's $2,489,151 budget in 2024-25 and 10.81% ($268,983) in 2025-26. Claremont's file says about 10% of about… |
| 'The SAU 6 superintendent in Claremont' (P3.3, P18.1) | Unity's superintendent since July 1, 2026 is Forrest Ransdell of SAU 109, hired by the Unity School Board; SAU 6's superintendent serves Claremont only (district-sau-governance 1, 6). |
| 'How many kids five years from now' (P8.1) | No five-year projection exists in the sources. The board's draft tuition sheet uses 103, 112 and 95 students for 2025-26, 2026-27 and 2027-28 (town-community-profile 4); the FY28 plan… |
| 'The December 9 tuition meeting' that people learned of 'right before it happened' (P11.2) | It has not happened yet: December 9, 2026 is the regular board meeting (and an SAU budget hearing). The cap language is in a policy packet dated October 21 (49 days ahead), on the November… |
| 'The extra state education aid Unity got this year' (P11.3) | The adequacy grant fell from $883,482 (FY2025) to $833,352 (FY2026) and is estimated at $862,197 for FY2027, which is $28,845 more than FY2026 but $45,379 less than the $907,576 estimate… |
| Enrollment 'dropped 35%' (P14.2) | Not by the state's counts: Unity Elementary fell 28.9% from 2015-16 to 2024-25 and resident students 24.6% from 2013-14 to 2024-25, and both rose in 2025-26 (derived); the brief's '171 in… |
| 'The town' has a five-year plan for the roof and heating (P14.3) | The school district, not the town, budgets and maintains the building (the town mows and plows for it under the 2026-27 budget). No roof plan, roof reserve or five-year heating plan was… |
| A 'balloon' class (P17.2) | The district calls it a 'bubble'. In March 2025 it said the bubble added about $100,000 to the budget and held the tax effect to $0.00 with $100,000 from the tuition reserve; that reserve… |
| 'The FY28 budget increase' (P20.2) | There is no FY28 budget yet; the first draft is due to the board December 17, 2026. In the 2026-27 budget special education rose $81,249 (16.55%) and high school tuition $29,429 (3.88%)… |
| Question 2 passed at 71.7%, so a cap may apply (Brief) | Yes, unofficially: 460 to 182 for the school district and for SAU 109, which are the same voters, and a cap approved in November 2026 first applies to the FY2028 budget voted in March 2027… |
| The board is capping tuition and families would pay the difference (P2.1, P5.1, P10.1, P19.2) | Partly. The board is considering a cap, not applying one: the district's own notice says "No decision has been made." The December 9 draft would pay up to a formula amount and make… |
| The town will vote on the proposed tuition cap (P3.2) | Not as written. The cap is a board policy adopted by readings at board meetings (district-tuition-contracts 4); the March 14, 2026 district meeting warrant had no tuition cap article… |
| A student already at Stevens may be "grandfathered" (P5.1) | Unknown. No version of the draft mentions students already enrolled (district-tuition-contracts 14). In the draft's formula Stevens is one of the three lowest-priced schools, so on 2026-27… |
| Unity sends tuition to four schools instead of one contract rate (P8.2) | Supported, with a correction. Unity's policy lets each student choose among approved schools (high-school-tuition-options 7); the Stevens agreement is a two-year contract the board says is… |
| The gap is "$1,000 or $10,000" (P11.1) | On the rates Unity's board heard in February 2026 the gap would be $0 at Stevens and Sunapee, about $450 at Newport and about $850 at Fall Mountain under the December 9 formula… |
| Stevens $16,000, Fall Mountain about $19,400 (P11.1) | Stevens: $16,000 was Unity's last agreed rate (expired June 2026), and Claremont set $17,000 for 2026-27 (table unity_high_school_tuition_rates_reported). Fall Mountain: $19,400 is the… |
| The December 9 tuition meeting "happened" (P11.2) | It has not happened yet. The district posted a notice on November 23 for the December 9 meeting at 5:30 p.m. (district-board-and-public-input 2). The cap language had been in public board… |
| A cap is a board policy or a warrant article (P20.1) | The sources show a board policy. The board's page says it "establishes District policy"; JFAB has been adopted by readings (district-tuition-contracts 4). State law says "the local board… |
| An anchor school "like Croydon does with Newport" (P20.3) | Wrong in one way. Croydon's anchor is Kearsarge; Newport is one of 12 alternative schools, was replaced in October 2025, restricted in April 2026 and reapproved on May 19, 2026… |
| Unity's tuition policy "names an anchor high school of record" ((brief)) | It uses the word "ANCHOR" as a placeholder and names no school (district-tuition-contracts 1). |
| The welding and mechanics programs are at the tech center in Claremont (P2.3) | Wrong campus. Welding and automotive technology are taught at SRVRTC-Newport. The Claremont campus teaches building construction, plumbing and heating, machine tool (no high school… |
| A kid who has "only ever been in a 10-person class" (P4.2) | About right. In 2024-25 Unity Elementary had 5 to 14 students per grade (7 in grade 8), and its average class size in grades 5 to 8 was 9.7 in 2024-25 and 10.8 in 2025-26 (site data). The… |
| "Hundreds of teenagers" at Stevens and Sunapee (P4.2) | Stevens: 474 students in grades 9 to 12 in 2024-25 (site data). Sunapee: 133 in grades 9 to 12 on October 1, 2024 (the district's own count), so Sunapee's grades are far smaller than… |
| Stevens lets Unity kids take AP right away (P10.3) | Stevens lists no AP course in its 2026-27 program of studies (two in its 2024 profile). It does list Early College courses, and one of them, American Sign Language I, is open from grade 9. |
| Sunapee lets Unity kids take AP right away (P10.3) | Partly. Sunapee's AP Computer Science Principles is open to grades 9 to 12 with no prerequisite, AP Seminar is for grade 10, and the other AP courses are for grades 11 and 12 (Sunapee's… |
| "Beyond two years of Spanish" is the usual limit (P13.2) | Not at every school. Newport no longer offers in-person world languages. Stevens lists Spanish I to V and American Sign Language I and II. Sunapee lists Spanish I to V. Fall Mountain lists… |
| Friends at Stevens get a bus right to the tech center (P19.1) | True as far as it goes, but it is a school-day bus between buildings. Stevens's handbook says the district provides a bus for Stevens students taking SRVRTC courses at the Claremont or… |
| Getting to Fall Mountain takes "forever in the morning" (P19.1) | By car, Fall Mountain is 18.2 miles and about 43 minutes from Unity Elementary, against 16 minutes to Stevens, 26 to Newport and 37 to Sunapee (derived; times without stops). No source… |
| Unity has no teen rec space or bus (P19.3) | Consistent with what was found: the town's website lists no recreation department, and its own search for "recreation" returns nothing. Unity's busing policy covers grades K-8 and career… |
| The district may "actually run a bus" to Newport or Fall Mountain (P2.2) | No source found says it does. Policy EEA names K-8 and career center students only. |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Earlier files (`additional-data/district-practices.md`):** its table row for Unity (line 212) says kindergarten day length, cutoff and preschool were "not found" or "state count only"; this file's kindergarten-day-length 1, kindergarten-entry-cutoff 1 and district-preschool 1–3 fill them (the draft handbook was not on the district site when that row was written). Fact 87 (registration through the main office,…
- **Tuition file (`unity-high-school-tuition-and-choice.md`):** policy JFAB says a family "shall assume the financial responsibility for transportation costs" above the Maximum Approved Tuition Rate (raw/high/unity/usb-policy-JFAB-tuition-2026-03-11-packet.txt); the March 2026 school meeting minutes also say "Transportation costs are the parent's responsibility" in the open enrollment discussion…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: drive.google.com (5), www.education.nh.gov (4), www.sau43.nh.gov (2), townofunitynh.org (1), www.yahoo.com (1), docs.google.com (1), www.nhes.nh.gov (1), www.sau109.org (1), www.sau60.org (1), www.sau85.org (1), newportrecreation.recdesk.com (1). Chrome pass, December 5, 2026 (one Sonnet agent for Grafton, Cornish, Unity and Rumney): no facts added. Unity's Google Docs board policies (ECAF, EEA, EBCD, IMBA, JEB) answer "You need access" even with the user's Google account signed in; the other policies on that list were skipped and access was not requested. The board's Drive has nothing newer than the November 18 policy packet and the September 9 minutes, and no December 9 packet.
