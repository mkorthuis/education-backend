# Deering: Research for Ask NH Education Facts

Cited facts and figures for answering Deering, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Deering's students attend Hillsboro-Deering Elementary (HDES, preschool to grade 5), Middle School (6–8) and High School (9–12), all on Hillcat Drive in Hillsborough, in the Hillsboro-Deering Cooperative School District (SAU 34, with Washington and Windsor), with the Concord Regional Technical Center for career programs.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `hdes-and-families-from-deering.md` | School Buses, Routes and Storm Closings; Roads, Sidewalks and Safe Routes Near Schools; School Hours, Care, Calendar and Absences; How Schools Reach Families; Counseling, English Learners and Student Support; Volunteering, Donating and Partnering With Schools; Local Help With Families' Costs; School Meals, Prices and Applications; Public Library Services: Hours, Study Rooms and Online Learning | 11 | 31 | 2 | 2.2 MB |
| `hdes-support-and-middle-school-from-deering.md` | Getting a Child Tested, Speech Therapy and Who to Contact at HDES; When an IEP Must Be in Effect and How a Parent Asks for a Meeting; Kindergarten Classes and Classroom Help at HDES; Math Classes and Placement at HDMS; Advanced Middle School Courses for High School Credit, and Music,…; Hillsboro-Deering's State Test Results Against Hopkinton, Henniker,…; Bullying Reports at HDMS and Who Receives Them; Checking Grades Online at HDMS and HDHS; Starting at HDMS, Including Orientation and Lockers | 15 | 60 | 7 | 2.0 MB |
| `hillsboro-deering-high-and-crtc-from-deering.md` | Hillsboro-Deering Students at the CRTC From Deering; Homeschooled Students From Deering at the CRTC; Alternative Program, ELOs, Class Size, Health Courses and…; Sports and the CRTC Day at HDHS; Section 504 Plans at SAU 34 and HDHS; Who to Talk To at HDHS, and Attendance; Emergency Medical Services Licenses and the Age of 18; How Registered Apprenticeships Work in New Hampshire; Scholarships for Deering Seniors | 9 | 39 | 4 | 14 MB |
| `money-and-governance.md` | School Taxes and State Aid; Property Tax Exemptions, Credits and Relief; School Budget, Costs and Pay; Sharing an SAU: Seats, Votes and Costs; School Board Meetings and Public Input; Consolidation and Cooperative District Studies; Tuition Contracts With Other Districts and Schools; District Goals, Performance Measures and Public Reports; Public Library Services: Hours, Study Rooms and Online Learning | 13 | 53 | 4 | 13 MB |
| **Total** | | **48** | **183** | **17** | **32 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.35 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Deering"`): 183 facts, 17 tables, 17 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 33 partial, 27 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Hillsboro-Deering Cooperative 106, town Deering 47, sau 34 15, (no place) 9, town Hillsborough 2, town Antrim 1, district Washington 1.
- **Pending facts:** 3 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 32 MB; each is under 100 MB.
- **Quotes:** 427 of 470 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Hillsboro-Deering High School's Red Blanket Project, part of its Advisory program, checks in with students during the ye… (`hillsboro-deering-high-and-crtc-from-deering.md` fact 2) | `raw/high/hdhs/hdhs-handbook-2025-26-excerpt-staff-redblanket-attendance.txt`: every figure in the fact found in the saved copy |
  | The Hillsboro-Deering School District's 2026 Summer Food Service Program ran at the Contoocook River Cooperative at 100… (`hdes-and-families-from-deering.md` fact 1) | `raw/elementary/newsletters/sau34-community-news-2026-09-25-excerpt.txt`: every figure in the fact found in the saved copy |
  | At its March 15, 2025 town meeting Deering raised its elderly property tax exemption (taken off assessed value) to $85,0… (`money-and-governance.md` fact 1) | `raw/money/town-reports/deering-2024-annual-report-excerpt.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 23 facts have every figure there; 2 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 61 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| Nearby districts "like Hopkinton or John Stark" can be compared with Hillsboro-Deering's math and reading… (P3.2) | John Stark Regional is a high school only (Henniker and Weare students, grades 9 to 12), so it compares only in grade 11; Henniker and Weare are the districts to compare at grades 4 and 8.… |
| An honors or accelerated track exists in middle school (P6.1) | Not under that name. HDMS has a separate "Algebra" class beside "8th Grade Math" in grade 8, and policy IMBD lets 7th and 8th graders earn high school credit with the high school… |
| There is a late bus back to Deering (P6.2) | No. The 2026-27 route sheets list no late or activity run; route 71 leaves HDMS at 2:21 p.m. (route 72 prints no departure time) and clubs run until 3:30 (district-transportation 1;… |
| The principal's responsiveness and bullying and phone use can be judged (P6.3) | Only counts and rules are posted: HDMS reported 9 bullying incidents for 2024-25 (5 found to be bullying); the policy sets notice and investigation deadlines; no source measures how fast… |
| A parent can get a child tested for an IEP or extra reading help at HDES (P7.1) | Yes. A written referral goes to the HDES Special Education Coordinator; the IEP team meets within 15 business days; the state rule gives 60 days to finish testing, while the district's… |
| A homeschooled 14-year-old can take a lab science class or play soccer at HDHS (P9.1) | Yes, by written request to the HDHS principal under policy JJJ; the same physical, ImPACT test, insurance and fees as enrolled athletes apply, and the student is placed as a transfer would… |
| A yearly letter of intent goes to SAU 34, which handles end-of-year assessments (P9.3) | Not required since July 1, 2026 except to use district programs or to withdraw a child from a public school, and the yearly evaluation was repealed; SAU 34's page still posts the old… |
| Arts may have been cut in recent budgets (P15.1) | Not shown. Band, chorus, art and drama exist at HDMS and HDHS; the FY27 budget removed eight teaching positions without naming subjects (district-enrichment-and-advanced-learners 2–5). |
| The district bus still serves a child at a private school or microschool near Henniker or Concord (P16.1) | No source shows it. A district needn't bus beyond its limits, schools near Henniker and Concord are outside the district, and the EFA law mentions only paying a transport provider;… |
| Families use private or charter schools within about 45 minutes (P16.2) | Seven private or charter schools are within 45 minutes by car; no source says which ones Deering families use (town-school-options-nearby 3–6; table… |
| Re-enrolling mid-year is smooth (P16.3) | No posted rule or form covers a return from private school or an EFA; registration under policy JFAA and placement under policies JG and IK apply, and the SAU's return form is for home… |
| There is a summer orientation or locker walk-through (P17.1) | None found. HDMS held a Parent Night and a Step Up Day in May 2026 and an open house in September; policy JFAA says principals meet new children and parents (school-programs-after-grade-6… |
| Sixth graders have sports and need a physical before tryouts (P17.2) | HDMS teams are open to "all eligible student-athletes" with no grade limit posted; policy JLCA requires a passed physical, repeated each school year, before taking part in any school team… |
| Grades are online in PowerSchool or Google Classroom (P17.3) | PowerSchool. HDMS's handbook names only PowerSchool; HDHS says PowerSchool and/or Google Classroom (district-family-communication 1–3). |
| Preschool speech therapy transfers automatically on day one of kindergarten (P20.1) | The rule is that a district must have an IEP in effect for the child at the start of each school year and review it at least yearly, so services follow what the IEP says, not the preschool… |
| Kindergarten classes are small and have a paraprofessional (P20.2) | About 15.5 children per kindergarten teacher in October 2025 (62 children, 4 teachers; 12 to 13 when there were 5 teachers); no general classroom aide: 0.5 full-time-equivalent regular… |
| A parent can email someone first about speech goals (P20.3) | The child's special education teacher or speech-language pathologist, then the HDES Special Education Coordinator, then SAU 34's Director of Student Support Services; a written request for… |
| The district runs a bus to Concord (P2.1) | **Yes.** HDHS's handbook lists a CRTC bus from HDHS (juniors leave 10:20 a.m., seniors 8:35 a.m.), and the CRTC says transportation for sending-school students "is provided at no charge"… |
| Half his day is spent in Concord (P2.2) | **Roughly.** The CRTC class is one 90-minute class a day, but the bus is away about 41% (juniors) to 43% (seniors) of the school day (cte-center-programs 3, **derived**). |
| He may not be able to play varsity sports (P2.2) | **Not stated either way.** HDHS's athletic handbook has an 8:00 a.m. arrival rule and no mention of CRTC students; the CRTC bus is back at HDHS before the 2:10 p.m. end of the school day… |
| Local apprenticeships or internships for school credit (P2.3) | **ELOs can carry credit; no named local employer program found.** Paid work can earn ELO credit (Hillsborough's school-programs-after-grade-6 9–10), and registered apprenticeships can… |
| Homeschooled kids in Deering get CRTC free (P9.2) | **Correct for its region, and Deering is named in it.** The CRTC says its programs are free to home-schooled students "within this region" and lists Deering among 30 participating towns;… |
| VLACS during the school day frees up his schedule (P10.1) | **Partly.** Policy IMBA lets a student take an approved VLACS course with the principal's written approval, but "during the regular school day at the school site" (Hillsborough's… |
| Scholarships funded by Deering town groups (P11.3) | **Partly.** Deering's trustees hold three funds with the purpose "Scholarship" but the town report shows no payout in 2023 or 2025, and in November 2026 the trustees sent $810.56 to the… |
| An alternative high school program exists (P12.1) | **Correct.** Its eligibility criteria aren't posted. It was in rented space in Deering (the Deering airport) through 2025-26, and the FY27 budget assumed a move to the main campus; where… |
| A 504 plan lists what teachers follow day to day (P12.2) | **Teachers must follow the written plan.** SAU 34's slides tell teachers to implement a 504 plan "as written"; what the plan contains is set by the student's team and no list for anxiety… |
| A "student support coordinator or social worker" (P12.3) | **Neither title is listed at HDHS.** HDHS lists three counselors, a school psychologist, a behavior interventionist and a nurse; the title "Student Support Coordinator" is an HDES role and… |
| Private lessons or community theater as an ELO (P15.2) | **Possible by the policy's words, decided case by case.** The ELO policy names "private instruction" and "performing groups"; no approved example of community theater was found… |
| Health science only at the CRTC (P19.1) | **Mostly.** HDHS teaches Anatomy and Physiology, Kinesiology, Health and Wellness and a First Aid/CPR/AED course; nursing assistant and EMT training are CRTC programs, applied for in grade… |
| EMT-adjacent certifications before graduating (P19.3) | **EMT training yes, a license not before 18.** CRTC Emergency Services II prepares students for the EMT-Basic exam; state law requires an EMS license holder to be 18 except as an… |
| Enrollment in SAU #34 is "pretty flat" (P4.1) | Partly. Hillsboro-Deering's October enrollment, preschool included, fell 6.8% from 1,040 (2021) to 969 (2025); Deering's own resident students were close to flat (193 in 2019-20, 182 in… |
| The Deering school tax bill "keeps going up" (P4.1) | Partly. Deering's two school taxes together (local education and state education) fell in 2021 and 2022, then rose 19.6% in 2023, 3.5% in 2024 and 5.0% in 2025 (derived), $3,773,030 in… |
| A cost split among "Hillsborough, Deering, and Windsor" (P4.2) | No. Windsor isn't a member of the cooperative; Deering's share is divided with Hillsborough only (Hillsborough's file, district-tuition-contracts 1-3, covers Windsor's tuition and its… |
| Deering may pay more than its "fair share" (P4.2) | "Fair" is a judgment. The figures: Deering had 19.3% of the pupils and 29.7% of the equalized valuation in the 2024-25 formula, a 24.5% share; it paid 28.7% of the two towns' school taxes… |
| A "next" School Board budget workshop (P4.3) | Yes: Monday, November 30, 2026 at 6:00 p.m. (snow date December 7), the day after this research was gathered; later dates are December 21, January 4 and the January 12, 2027 hearing. |
| An "old schoolhouse and library setup" in Deering Center (P11.1) | Yes, the District 1 Schoolhouse/Library, reached by a walkway from the Town Hall parking area. It opens Saturdays 10 a.m. to 1 p.m. from late May to early October, has no heat or water,… |
| How much of the rate goes to schools, against Antrim and Weare (P13.1) | Schools took 66.2% of Deering's 2025 rate, 60.9% of Antrim's and 76.0% of Weare's (derived). |
| "Decent high-speed internet out on the back roads" (P13.3) | No road-by-road source was found. Deering's 2021 hazard plan says "Fiber optic is available for many" and names one cell tower; Deering isn't among the 227 towns on the state's 2025 list… |
| SAU #34's budget is voted at an "annual district meeting" (P18.1) | Partly. Hillsboro-Deering votes by official ballot (SB2); the SAU budget is a separate article whose yes and no votes from all three districts are added together, and it can't be amended… |
| A central office "shared with Washington" (P18.2) | SAU 34's office is shared by three districts: Hillsboro-Deering, Washington and Windsor. |
| A "plain-English breakdown" of per-pupil spending against test results (P18.3) | Partly. The district's ballot did print both measures side by side in March 2026 (45% English, 37% math, 41% science; $25,410 to $27,663 per pupil), but no plain-English explanation of how… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Hillsborough `money-and-governance.md`:** (1) DRA's figures fill its gap in table hd_local_school_appropriation_by_town for 2025-26: Deering $4,478,679 (DRA 2025 breakdown; Hillsborough's $11,294,650 from the site's data). (2) district-board-and-public-input 4 and district-budget-and-cost 9 are confirmed and extended by the district's November 24, 2026 FY28 brochure (March 2, 2027 annual report date; February 1…
- **Antrim `money-and-governance.md` and Weare `money-and-governance.md`:** consistent: Antrim's 60.9% school share of its 2025 rate (district-tax-and-state-aid 1) is the same figure derived here; Weare's two-district rate (district-tax-and-state-aid 1) is why its school share is the highest of the three.

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: drive.google.com (2), www.nhes.nh.gov (2), www.facebook.com (1), hdes.sau34.org (1), sites.google.com (1), www.myschoolsupplylists.com (1), hillsboroughnh.org (1), docs.google.com (1), sau34.org (1), www.education.nh.gov (1), www.deering-nh.com (1), scholars.unh.edu (1), www.deering.nh.us (1), thecrtc.fsenrollment.com (1). Not yet opened in a browser.
