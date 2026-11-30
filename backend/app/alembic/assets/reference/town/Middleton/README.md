# Middleton: Research for Ask NH Education Facts

Cited facts and figures for answering Middleton, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Middleton's students attend Middleton Elementary School (MES, in town; about 155 students) in the Middleton School District, then Kingswood Regional Middle School (7–8) and Kingswood Regional High School in Wolfeboro under a tuition contract with the Governor Wentworth Regional School District (check the grades and the contract), with the Lakes Region Technology Center; Middleton doesn't sit on the Governor Wentworth board.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `kingswood-and-lrtc-from-middleton.md` | The Lakes Region Technology Center for Middleton's High School…; Fees Families May Pay; Middleton's Buses to Kingswood, the Late Bus and Getting There; Kingswood by Contract and the Other High Schools Nearby; Middleton's Tuition Agreement With Governor Wentworth; Entering Kingswood From Home Education; Middleton Students at Kingswood Middle and High; Spanish and French in Seventh Grade; Soccer at Kingswood | 10 | 34 | 4 | 10 MB |
| `middleton-elementary-and-families.md` | School Hours, Care, Snow Days and the Calendar at Middleton Elementary; Middleton's Buses, Routes, Delays and Release Rules; The Middleton Integrated Preschool; Kindergarten Day Length by District; Lunch Prices, the Lunch Account and Free and Reduced-Price Meals at…; Field Trips, Supplies, Gear and Donations at Middleton Elementary; How Middleton Elementary Reaches Families; The Alpaca Pals PTA, Volunteers and Donations; Reading Help and Title I Status at Middleton Elementary | 14 | 54 | 2 | 1.3 MB |
| `middleton-elementary-support-and-choices.md` | Classes, Paraprofessionals, the Nurse and the Reading Specialist at…; Special Education, Related Services and the Move to Kingswood for…; Who Writes the IEP When a Child Attends Another District's School; Test Results and What Middleton Elementary Is Doing About Reading…; Gifted Pull-Outs and Enrichment at Middleton Elementary; The School Counselor, Trauma-Informed Work and Mental Health Help; Recess at Middleton Elementary and Its Cold-Weather Rule; Injuries When the Nurse Is Out, Drills, the Emergency Plan… | 15 | 72 | 2 | 8.9 MB |
| `money-and-governance.md` | Last year's "deficit" and "surplus in benefits"; Not a freeze; Tuition and superintendent services are both 10-year contracts; "Switch" is wrong; Buses; School tax cap | 12 | 74 | 5 | 6.3 MB |
| **Total** | | **51** | **234** | **13** | **27 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.43 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Middleton"`): 234 facts, 13 tables, 13 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 43 partial, 16 full, 1 data only.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Middleton 170, district Governor Wentworth Regional 24, town Middleton 17, sau 69 11, (no place) 5, district Brewster Academy 2, district Prospect Mountain JMA 1, district Farmington 1, district Cornerstone Christian Academy 1.
- **Pending facts:** 5 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 27 MB; each is under 100 MB.
- **Quotes:** 708 of 747 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Middleton Elementary's share of students proficient on the state tests was 33% in English, 39% in math and 14% in scienc… (`middleton-elementary-support-and-choices.md` fact 2) | `raw/middle/school/mes-needs-assessment-spring-2026.txt`: every figure in the fact found in the saved copy |
  | Middleton Elementary's school nurse worked under a contract with Huggins Hospital in 2025-26, Huggins said it would not… (`middleton-elementary-support-and-choices.md` fact 7) | `raw/middle/qa/msb-public-input-qa-09.10.2025.txt`: every figure in the fact found in the saved copy |
  | On May 13, 2026 the Middleton School Board voted 2 to 1 "To eliminate the Full Time Head Custodian position and create a… (`middleton-elementary-support-and-choices.md` fact 1) | `raw/middle/minutes/msb-minutes-2026-05-13.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 48 facts have every figure there; 13 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 45 derived facts were skipped.
- **Done in review:** a student's first name was removed from two saved copies of the November 10, 2025 board minutes, and 34 stray `*-E` files (copies left by `sed -i -E` on macOS) were deleted from the raw folders.

## Premises checked

| Question says | What the sources show |
|---|---|
| LRTC offers welding and auto tech, and Middleton may cover the fees (P3.1) | Auto tech yes (a three-year program; grades 10–11 for Automotive I). Welding is not a program of its own in 2026-27: it is part of Collision Technology, introduced in Automotive, and… |
| The Middleton bus goes to Wolfeboro, and a late bus may exist (P3.2) | Yes for the morning and 2:30 PM runs (first stops 6:00 and 6:15, arrival 7:05 and 7:00). A 5 PM late bus runs Monday to Thursday, but only one passage of the middle school's handbook names… |
| Kingswood may count "homeschool credits" or make a student repeat classes (P7.3) | A student entering grade 9 has no high school credits to transfer; Kingswood reviews eighth-grade work and may test placement. Policy IK awards credit for demonstrated competencies,… |
| Middleton families may choose Kingswood, Prospect Mountain or Farmington (P8.1) | Not under the tuition agreement: Kingswood is the contract school to June 30, 2035. Prospect Mountain and Farmington take outside students by open enrollment or application, but no… |
| A ride home costs "40 minutes round trip" (P10.1) | About 47 minutes (derived: 23.6 minutes each way by model route from Middleton Elementary; a home elsewhere in town differs). |
| Wolfeboro and Tuftonboro students "have known each other forever" (P10.3) | Not testable. KRMS's seventh grade drew from eight towns in 2025; Middleton's 14 were 8% of 168. No source describes friendships. |
| "Running Start" classes at Kingswood (P11.1) | CCSNH titles the program "Early College At Your High School" (its web address still says running-start). Kingswood lists 15 Early College courses; STEM courses are tuition-free, others… |
| Spanish or French start in 7th grade (P12.3) | Both are exploratory classes at KRMS; how long a seventh grader studies one isn't published. |
| Kingswood has JV soccer and Middleton parents carpool (P15.1) | The profile says athletics has "JV & Varsity Level" and the handbook lists girls and boys soccer; a JV soccer team isn't separately confirmed, and no source describes carpools. The late… |
| A parent may drop an eighth grader off instead of the bus (P18.1) | No rule against it was found. At KRMS students arriving before 7:00 AM must wait outside; breakfast runs 7:00 to 7:24. Which district the child belongs to depends on which side of the… |
| Brewster Academy is the private comparison (P18.2) | Brewster's pages list 3 AP-labeled math and 2 AP-labeled science entries; Kingswood lists AP Calculus and AP Biology, plus Early College Chemistry, Anatomy and Physiology and Statistics. |
| Middleton students may be treated differently from Wolfeboro students (P20.3) | Nothing in the published rules uses a student's town; the agreement's text isn't posted and no outcomes by town are published. |
| MES may have an after-school child care program next year (P1.1) | Not confirmed. MES runs none in 2026-27. The Board worked with Champion Childcare from April 2026, but Champion "could not support the agreement as presented," so the program "will not be… |
| MES offers full-day pre-K (P1.2) | No. The Middleton Integrated Preschool meets Monday to Thursday 8:30 to 11:00 at $100 a month, for Middleton residents age 3 to under 5 on September 30, with a lottery when applications… |
| The Middleton bus may or may not come down the Sunrise Lake roads in winter (P2.2) | Can't be settled. Blue Bus 07 has stops at intersections including Lakeshore Drive and Sunrise Road (marked "BEACH"); stops are set each year by the transportation supervisor, drivers may… |
| A drop-off before 6:45 a.m. (P6.1) | No school drop-off that early exists or is posted; the earliest posted times are breakfast and the first bus at 8:30. Country Kids Daycare, the town's one licensed program, opens at 6:30… |
| Middleton's calendar might follow Kingswood's on a Wolfeboro snow day (P6.2) | Partly. Middleton's own board approves its calendar, which has the same dates as Governor Wentworth's except make-up days (June 21–24 against June 22–25). Its closing guidelines copy… |
| MES serves hot lunch every day and has a lunch account (P6.3) | An account: yes, through MySchoolBucks (pre-pay; alerts at five days or $10). Hot lunch every day: not stated in any page read. Prices are $1.50 breakfast and $3.75 lunch in the handbook… |
| Middleton has a town library with a story hour or playgroup (P8.3) | No town library exists. MES students ran a Tiny Tots Playgroup on May 9 and June 13, 2026; the nearest story time found is at New Durham's library (town-library-services 1;… |
| A free and reduced lunch or weekend food backpack program exists (P10.2) | Yes for lunch (apply any time; one form per household). A weekend food program covering Middleton children in preschool to grade 6 exists: End 68 Hours of Hunger, through the school. For… |
| The 6th grader might ride the 7th grader's bus (P11.3) | Not the same ride. The elementary run and the Kingswood run use the same two numbered buses, but 90 to 100 minutes apart (district-transportation 2–4). |
| MES may offer summer learning or camps in town (P15.2) | None found; the website's "Summer Program" page is empty (town-recreation-and-summer 3). |
| Free after-school tutoring may exist at MES (P15.3) | None found. Reading help happens in the school day; Champion's paid program would include homework help (district-curriculum-and-assessment 1). |
| The bus driver can be told only the grandparent may collect the child (P16.2) | The school's dismissal rule lets only parents, guardians or named, ID-carrying persons collect a child; children in grade 2 and below need a parent or older sibling at the stop. No… |
| Help exists in town for supplies, coats and trip fees (P16.3) | Not at the school: the family is responsible for coats, no fee help is posted, and the principal asks for donated supplies. The town welfare office refers families to agencies; Strafford… |
| The PTA is called Alpaca Pals (P17.1) | Confirmed. The Board's minutes use "Alpaca Pals PTA" and "PTO/Alpaca Pals"; it meets in the evening and helps with school and town events (district-volunteers-and-partners 1). |
| A two-hour delay moves the bus exactly two hours (P17.3) | Not stated. A two-hour delay is recommended when roads should be acceptable within two hours, decided by 6:45 a.m.; no delayed pickup times are posted (district-transportation 8). |
| Buses have cameras and GPS (P19.3) | Cameras: the Board's policy ECAF authorizes video and audio on buses and the bus rules say cameras "may be used"; the October 14, 2026 hearing discussed "current use of video recording on… |
| There are licensed daycares in Middleton (P20.2) | One: Country Kids Daycare, a licensed family child care program (15 places, ages 6 months to 13 years, 6:30 a.m. to 5:30 p.m.) with a wait list on November 13, 2026 (town-child-care 1). |
| The nurse may be out with no substitute (P1.3) | Partly. The district hired its own nurse (100%, 2026-27) after Huggins Hospital ended its contract, and the Board voted down a cut to 5 hours a day. On October 14, 2026 the assistant… |
| MES test scores are "pretty low" (P2.1) | Mixed. In 2024-25 MES had 32% proficient in English and 39% in math (state 55% and 42%); in spring 2026 the district reports 47% in English and 49% in math, with grades 3 and 4 math above… |
| Decent private schools are within a reasonable drive (P2.3) | Eight private schools lie within about 30 road miles (Brewster Academy 26 minutes, Seton Academy 28, Cornerstone Christian Academy 31, Saint Mary Academy 38, Tri-City Christian Academy 40,… |
| MES has had vacant paraprofessional jobs all year (P5.1) | Partly. The principal reported one vacancy on September 9, 2026 and understaffing in paraprofessionals and substitutes on October 14; the district said in 2024 it couldn't fill all aide… |
| MES hands the IEP to Kingswood Middle, or the family must start over (P5.2) | The IEP continues; no restart is described. Governor Wentworth staff manage Middleton's IEP and 504 cases at the middle and high schools, the same SAU director serves both districts, and… |
| MES shares a speech therapist with Wolfeboro (P5.3) | Not stated. Speech and language services are contracted, no therapist is on MES's staff lists, and the days are not posted (district-special-education-services 2 to 3). |
| A homeschooler "registered in Middleton" may join Kingswood Middle teams or band (P7.1) | Unsettled. Since July 1, 2026 no registration exists. Middleton's policy JJJ covers programs the district offers (preschool to grade 6); Governor Wentworth's JJJ covers pupils residing in… |
| A yearly homeschool evaluation is dropped at the Middleton school office or the SAU 49 office (P7.2) | Outdated. The yearly evaluation and notice were repealed July 1, 2026. Middleton's SAU 69 and Governor Wentworth's SAU 49 share one office, address and phone (district-homeschool-access 3… |
| Grades might be combined if enrollment drops (P8.2) | Considered, not recommended. The March 23, 2026 workshop discussed combining two fourth-grade classes and half-day kindergarten and dropped both. In 2026-27 every class is a single grade,… |
| There are custodial cuts at MES (P11.2) | Confirmed. On May 13, 2026 the Board voted 2 to 1 to replace the full-time head custodian with a part-time custodian ("a one-year only solution"); on October 14 the principal said… |
| MES offers gifted or enrichment pull-outs (P12.1) | None found. No program, coordinator or policy for gifted students is posted; the school adjusts by skill group (district-enrichment-and-advanced-learners 1 to 3). |
| MES has a full-time guidance counselor (P16.1) | One counselor is on the payroll and the 2026-27 directory lists a School Counselor after the previous one resigned in May 2026; full-time status isn't posted (district-student-support 1 to… |
| Recess is outside even in January (P17.2) | Yes, unless the "feel-like" temperature is below 15 degrees Fahrenheit; families supply the gear and no source says what is kept at school (district-pe-outdoor-and-athletics 1 to 2). |
| MES has a generator to stay open in a power outage (P19.1) | No generator is documented. The Board hoped to buy one with ESSER money in 2025 but "there had been a problem getting all the information"; the town's draft hazard plan lists standby power… |
| There is a plan for evacuation and parent pickup (P19.2) | A plan exists but isn't public. The school filed its emergency operations plan on October 14, 2026, began reunification talks with police, fire and Homeland Security in December 2025, and… |
| Parents' views of MES can be learned (P20.1) | No survey was found. GreatSchools shows a 4/10 rating and two 2020 reviews; public comment at 2026 meetings was mixed (school-rating-sites 1 to 2; district-board-and-public-input 1 to 3). |
| Middleton has no seat on the Governor Wentworth school board (P3.3) | **Right for a voting seat.** The GWRSD roster lists nine voting members (six town seats and three at-large) and a non-voting student representative. Middleton's School Board names its own… |
| A deficit last year, with a surplus in benefits (P4.1) | **Partly right.** The whole 2025-26 budget ended near break-even (surplus of $5,562.47, later a preliminary $23,130.19). The overspending was in special education lines; the health… |
| Middleton runs "our own tiny SAU and bus garage" (P4.3) | **Mostly not so.** SAU 69 is a single-district SAU whose office work is bought from SAU 49 (same address and phone). Middleton owns its buses; Governor Wentworth's transportation… |
| "Two buildings' worth of costs" (P9.1) | **No.** Middleton owns one school building (Middleton Elementary). Kingswood is the Governor Wentworth district's building; Middleton pays tuition for its students. |
| The state may pass open enrollment (P9.1) | **Not in 2026.** Both bills (HB 751 and SB 101) died when the session ended on August 19, 2026 (library `choice-open-enrollment-2026-bills`). |
| Buses may need a huge warrant article next March (P9.2) | **No such article posted.** The fleet is three buses (2020, 2022, 2025) since the two 2014 buses were sold in June 2025; the 2025 and 2026 warrants only put small amounts into the Bus… |
| Middleton "switched" to contracting its superintendent out of Wolfeboro (P9.3) | **No.** Policy CB (adopted November 8, 2017) already refers to the Governor Wentworth superintendent services agreement, and voters renewed it for 10 years in March 2025. |
| Calendar, bus routes and minutes sit on two sites (P12.2) | **Partly.** All three are on the SAU 69 site; Kingswood's information is on the GWRSD site. |
| The budget "freezes" again (P13.1) | **Not a freeze.** The 2026-27 budget is 5.4% higher than 2025-26 but below the default. |
| Kids using "state vouchers" (P13.2) | **Education Freedom Accounts.** The site's data gives Middleton's counts; the district posts no local count. |
| Pay is "way lower" than Farmington and Milton (P14.1) | **Can't be checked.** No source posts paraprofessional pay for Middleton, Farmington or Milton. Middleton's posted substitute rates are $100 a day (paraeducator) and $125 a day (teacher or… |
| Apply through the principal or the SAU 49 HR office (P14.2) | **Both are involved.** Postings run through the Governor Wentworth online application; some name the principal as the contact. |
| The tuition contract "comes up for renewal" (P18.3) | **Not until 2035.** The agreement runs July 1, 2025 to June 30, 2035. |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Money and governance (`money-and-governance.md`):** the February 8, 2025 deliberative session record in Middleton's 2026 annual report (raw/high/district/msd-annual-report-2026-excerpts.txt, PDF pages 9–15) gives the tuition agreement's formula and a board member's remark that the board had discussed "possibly tuitioning out students in another grade" and that doing so "would require a completely separate…
- **Elementary support and choices (`middleton-elementary-support-and-choices.md`):** Middleton's 2025 Article V (a full-time Diagnostic Prescriptive Teacher for grades 6–12, $102,220) failed 80 to 150, and the 2026 Article III proposes the same position; the deliberative session counted 55 special education students (15–20% of students) and said Kingswood's middle school case manager handles all sending towns (PDF…
- **Elementary and families (`middleton-elementary-and-families.md`):** the Kingswood bus runs in district-transportation 1 here repeat that file's facts 2 and 4 from the Kingswood side; the 2026-27 Enrollment Report shows 151 at Middleton Elementary on October 1, 2026 (grades Pre to 6: 6, 17, 18, 21, 15, 18, 32, 24) and 24 sixth graders moving up in 2027-28.
- **Wolfeboro `money-and-governance.md` (district-tuition-contracts 4) and `README.md` (line 72):** both say no source read mentions a phase-in of Middleton's tuition; Middleton's November 10, 2025 minutes do ("the 5-year phase-in of tuition payments to GWRSD to arrive at the appropriate per-pupil tuition amount"), which supports the places.yaml note (raw/high/minutes/middleton-school-board-minutes-2025-11-10.txt).
- **Wolfeboro `kingswood-high-and-lrtc.md` (district-classrooms-and-staff 2):** Middleton's own October 1, 2026 report puts 64 Middleton students at Kingswood High (and 37 at the Middle School) against the 70 and 31 of October 1, 2025.
- **Wolfeboro file (`money-and-governance.md`), district-tuition-contracts 4 and the places.yaml note:** Middleton's minutes and budget presentation confirm the 5-year phase-in of tuition toward Governor Wentworth's per-pupil cost (district-tuition-contracts 3 here), the 2025-26 rate of $14,959.03 and the 2026-27 rates of $17,753 and $17,575. The Governor Wentworth Board's April 6 and September 14, 2026 actions are…
- **Middleton `middleton-elementary-and-families.md`:** the SAU 69 Schools / Enrollment page gives Middleton Elementary's address as 396 South Main Street, which is Kingswood's street (the annual report and the school say 116 Kings Highway). Bus routes and the 2026-27 schedule are there; the bus history sheet and fuel arrangement are in district-transportation 1-5 here.
- **Library `district-practices.md`:** high-school-tuition-options fact 55 and district-sau-governance facts for Middleton are consistent with this file; its SAU 69 website entry (Google Sites) is correct as of November 29, 2026.

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: drive.google.com (2), gwrsd.nutrislice.com (1), www.des.nh.gov (1), www.facebook.com (1), www.seton.academy (1), www.niche.com (1), www.education.nh.gov (1), sites.google.com (1), middletonnh.gov (1), cornerstoneabc.org (1), www.revenue.nh.gov (1). **Browser pass, November 29, 2026 (Chrome):** 2 facts added. Seton Academy's own site (2026-27 tuition, EFA, address in Somersworth; town-school-options-nearby 4, and the Rochester distance row is flagged) and Niche's page for Middleton Elementary (school-rating-sites 3). Not read: the lunch menu (the vendor's page needs the user to accept its terms of use), DRA's 2026 rate sheet and the NH DES Sunrise Lake plan (PDFs), the Middleton-Governor Wentworth agreement (not posted), Kingswood's team pages (empty) and Prospect Mountain's open enrollment page (not found); NH DOE's gifted and talented page has no school reports.
