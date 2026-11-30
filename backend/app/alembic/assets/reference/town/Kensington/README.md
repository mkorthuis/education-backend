# Kensington: Research for Ask NH Education Facts

Cited facts and figures for answering Kensington, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Kensington's students attend Kensington Elementary School (KES; kindergarten to grade 5) in the Kensington School District, then the Cooperative Middle School (grades 6–8, in Stratham) and Exeter High School (grades 9–12) in the Exeter Region Cooperative School District, all in SAU 16, with the Seacoast School of Technology in Exeter as the career center.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `exeter-high-from-kensington.md` | Kensington's Share of the Cooperative's Middle and High School…; SST's Welding Program; Parking Permits at Exeter High; Exeter High and Kensington Elementary Next to Seacoast High Schools…; Sports at CMS and at Exeter High for Kensington Students; What CMS Sports Cost and What the Cooperative Budgets for Them; The NHIAA's Transfer Rule and Its Rule for Private School Students; How the Cooperative's Phone Policy Treats Social Media; Start Times: Who Decides, What the Record Shows and When It Is Light | 10 | 25 | 7 | 15 MB |
| `kensington-curriculum-support-and-cms.md` | Reading, Math, Report Cards and Testing at Kensington Elementary; Devices at Kensington Elementary; Advanced Math, Arts, Music and Library at Kensington Elementary; Special Education Staff and Steps at Kensington Elementary; Home Education and EFA Students at Kensington Elementary; Soccer and Other Teams at Cooperative Middle School; CMS Buses From Kensington; From Kensington Elementary to Cooperative Middle School; Purposeful People, Counseling and Support From Kensington Elementary… | 9 | 48 | 3 | 7.0 MB |
| `kensington-elementary-and-families.md` | Classrooms, Grade Groupings and Staff at Kensington Elementary; Public Preschool Programs by District; Kindergarten Day Length by District; Kindergarten Registration by District; School Hours, Care, Calendar and Absences at Kensington Elementary; School Buses, Routes and Storm Closings; How Schools Reach Families; School Meals, Prices and Applications; Fees and Costs Families May Pay | 15 | 82 | 2 | 21 MB |
| `money-and-governance.md` | Taxes.; Budget.; Cooperative and SAU 16.; Building.; Governance and choices. | 12 | 54 | 7 | 11 MB |
| **Total** | | **46** | **209** | **19** | **54 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.35 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Kensington"`): 209 facts, 19 tables, 19 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 37 partial, 23 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Kensington 143, town Kensington 33, district Exeter Region Cooperative 17, sau 16 11, (no place) 2.
- **Pending facts:** 29 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 54 MB; each is under 100 MB.
- **Quotes:** 512 of 535 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | At the March 11, 2025 vote the FY2026 KES operating budget of $4,500,298 passed 399 to 253, a petitioned article to cap… (`money-and-governance.md` fact 6) | `raw/money/town-report-2025-excerpts.txt`: every figure in the fact found in the saved copy |
  | A family worried about a preschooler's learning can contact SAU 16's Preschool Coordinator at 603-775-8644; every child… (`kensington-elementary-and-families.md` fact 2) | `raw/elementary/kes-preschool.txt`: every figure in the fact found in the saved copy |
  | On November 3, 2026 the energy consultant Energy Efficient Investments told the board that a 2017 look at the whole buil… (`money-and-governance.md` fact 2) | `raw/money/kes-board-minutes-2026-11-03-draft.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 33 facts have every figure there; 9 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 66 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| A 10th grader can do welding and electrical at SST around his regular Exeter classes (P4.1) | **Correct, with timing limits.** Both are SST programs: Welding is a two-year program that earns Great Bay Community College credit for WELD100; Electrical Technologies is new for 2026-27… |
| EHS "still" offers shop and tech classes (P4.2) | **Partly.** EHS's own 2026-27 program of studies lists no woodworking, metal, automotive or computer course; hands-on trades and computer science are SST programs. EHS does offer cooking,… |
| Student parking is "a nightmare" (P4.3) | **Not shown.** A sophomore, junior or senior with a license may apply for a $5 permit; no lot capacity, waitlist or limit on permits is published (Exeter file, district-transportation 4;… |
| Compare EHS with "Winnacunnet or Portsmouth" (P5.2) | **Possible.** The agent split's "Winnisquam" is a slip; Winnacunnet (Hampton) is the Seacoast school the question names. In spring 2025 EHS's juniors averaged 554 and 531 on the SAT,… |
| Counselors are spread thin by six towns (P5.3) | **Caseload below the state cap and national figures.** About 193 students per counselor (**derived**), under New Hampshire's 300 and the American School Counselor Association's 250; four… |
| KES and EHS scores can be set against Newburyport's and Amesbury's (P9.1) | **Only the SAT is close, and only loosely.** EHS's 2024-25 junior means (554 reading and writing, 531 math) are below Newburyport's (597 and 568), below Amesbury's in reading and writing… |
| "Talk at the school board" about later start times (P10.2) | **Not found.** No item on start times appears in the cooperative board's minutes from September 2025 to October 2026 or its packets through November 17, 2026. A 2012 news article says a… |
| CMS teams are "super competitive" (P12.1) | **Not measurable.** CMS's winter page lists 11 basketball teams across grades 6–8, plus wrestling, bowling, fencing and intramural basketball; how many students try out or are cut isn't… |
| Sports cost families out of pocket, with away games (P12.2) | **Mostly no fee found, with one exception.** CMS's bowling league costs $70 a participant; its wrestling flyer asks families for shoes and head gear; no EHS or CMS fee to play was found.… |
| An independent player may lose varsity eligibility (P12.3) | **Depends.** Playing for an out-of-school team does not by itself cost eligibility, but missing a school practice or game for it can: a first violation means missing the next four events… |
| "A lot" of Kensington families send children to St. Thomas Aquinas or Berwick Academy (P16.1) | **Not countable.** NH DOE doesn't publish private enrollment by town. Kensington's public school counts fall from 310 eighth graders to 294 ninth graders the next year across 12 cohorts, a… |
| Private school credits and math placement transfer "cleanly" (P16.2) | **Credits: the principal decides, from "approved schools."** Policy IK grants credit for similar courses at approved schools and gives pre-9th-grade credit only for Algebra I and two years… |
| A "real" cell phone and social media policy (P17.3) | **Phones: yes. Social media: not named.** Policy JICJ bans personal communication devices from the first bell to dismissal, lunch and passing time included; it doesn't name social media… |
| KES "has been talking a lot about competency-based learning" (P2.1) | **Confirmed.** KES's home page says it is "shifting towards a Competency Learning Model." Since 2026-27 every SAU 16 K–8 school uses one four-level scale (Beginning, Developing,… |
| A "tiny 140-kid elementary school" then "a huge regional middle school in Stratham with five other towns" (P3.1) | **About right.** KES had 142 students in 2024-25 (site data), 131 on September 1, 2026 (principal) and 129 in kindergarten to grade 5 on November 2, 2026 (SAU 16 report); CMS had 945 in… |
| CMS "starts at 7:25" (P3.2) | **That is the homeroom bell.** CMS buses and parents unload students at 7:00 a.m. and homeroom runs 7:25–7:29. SAU 16 posts no Kensington pickup times. |
| A late bus back to Kensington (P3.3) | **Yes, to KES.** CMS Late Bus 2, leaving 4:10–4:15 p.m., stops at Kensington Elementary, not at homes. |
| Whether KES has speech and OT therapists "in the building" or they "rotate from Exeter" (P7.1) | **In the building.** KES's October 2026 data lists a speech-language pathologist at 1.0 FTE, an occupational therapist at 0.8 and a physical therapist at 0.2; the psychologist and behavior… |
| An evaluation "in SAU #16" (P7.2) | **KES's page says 45 days; the state's limit is 60 days after consent.** The decision on a referral comes within 15 business days. |
| EFA money "changes how we register with SAU #16" (P8.1) | **Not by itself.** Kensington's policies ask for notice when a family withdraws a child from a district school or wants to use KES or CMS programs or tests; a family that uses an EFA only… |
| "Yearly homeschool evaluations" (P8.3) | **Out of date.** New Hampshire repealed the yearly evaluation on July 1, 2026; Kensington's policy IHBG (September 1, 2026) asks for none. SAU 16's posted sheet still cites the repealed… |
| "Everything on iPads now" (P13.3) | **No iPads found.** The sources name Chromebooks. New Hampshire law requires cursive and the multiplication tables by the end of grade 5; no KES source says how KES teaches them. |
| KES "uses that 'Purposeful People' program" (P17.2) | **Confirmed.** KES's home page names it, and the principal told the board in January 2026 it is "a curriculum adopted SAU wide." No program by that name was found at CMS. |
| A "full-time librarian, art teacher, and music teacher" (P18.2) | **Not a full-time librarian.** KES's handbook says the library is "staffed part-time" (state data: 0.50 FTE in 2025-26). In December 2025 and January 2026 the principal described changes… |
| "The shift to Infinite Campus and new state testing" (P18.3) | **No new K–8 state test is listed.** Infinite Campus is a family portal, not a test. SAU 16's 2026-27 letter changes only high school tests; KES gives i-Ready three times a year and the… |
| KES has full-day kindergarten (P1.1) | Not stated anywhere read. The handbook gives one bell schedule for kindergarten to grade 5 (8:40 a.m. to 3:10 p.m., kindergarten to grade 2 lunch at 12:00) and no half-day option. Call the… |
| There may be public pre-K in town (P1.1) | No. KES has no in-house preschool; its preschool program serves only children who get special education, in community partners' classrooms. The nearest district preschools (Exeter,… |
| KES lets out at 3:10 (P1.2) | Correct (handbook, calendar, home page). The YMCA runs after-school care at KES from 3:00 to 6:00 p.m. for kindergarten to grade 5; it lists no before-school care there. |
| A kindergartner can ride from the end of a Route 150 driveway (P1.3) | Not shown either way. The policy provides a bus to pupils who live a mile or more away, at stops the superintendent's office sets and posts each year; no KES route sheet is posted. At the… |
| The Infinite Campus portal is new (P2.2) | Correct for 2026-27: SAU 16 switched to it this year (Stratham's file, district-family-communication 1–3). KES report cards go out through it in January and June. Attendance is reported in… |
| About 140 students (P2.3 / P14.1) | Out of date. KES's home page still says "about 140" (its "Welcome to KES!" page says "about 135"); the school counted 133 on January 1, 2026, 131 on September 1, 2026 and 129 in… |
| Split classrooms (P2.3) | No source says whether KES combines grades. Its 2026-27 Curriculum Night list names one teacher under both first and second grade, and a staff page names one as "3rd Grade and 4th Grade… |
| Early release days need cover (P11.1) | KES has one scheduled early release in 2026-27, December 23 at 12:00 p.m. (lunch is served). Families must plan for unscheduled early dismissals too. No source says the YMCA opens at noon… |
| Free or reduced lunch and breakfast (P11.3) | Yes. At KES in 2026-27 reduced-price meals cost nothing, and priced meals are $2.35 for breakfast and $3.50 for lunch. The policy says no child is treated differently at the register. |
| PickUp Patrol sends bus-delay alerts (P13.1) | No. PickUp Patrol is for dismissal plans, absences and late arrivals. Bus-location and arrival alerts come from First Student's First View app, where a parent can add family members and… |
| A grandparent volunteer needs a background check (P13.2) | Yes, if the volunteer is "designated": a classroom or library volunteer or a field trip chaperone must have a state and federal criminal records check with fingerprints and… |
| An active PTA (P14.3) | KES has a PTO, not a PTA. Its meetings are open to everyone; its own website asked for a Google sign-in on November 29, 2026. |
| Parent-teacher conferences with evening or Zoom slots (P19.1) | KES holds student-led conferences in October and April. No source gives times or says evening or Zoom slots are offered. |
| A school resource officer or police patrols (P19.2) | No source names a school resource officer. The handbook says a Kensington police officer will be at the school at 8:15 and 3:10 "when available" to direct traffic on Route 150. Visitors… |
| The rate "just jumped to $14.73" (P6.1) | Correct. The town posted $14.73 on November 19, 2026, up $0.45 from $14.28 in 2025. |
| "Schools are over 77% of the whole bill" (P6.1) | Correct. Local school $10.34 plus state education $1.05 is $11.39 of $14.73, or 77.3% (**derived**); the town says education is about 77% of the 2026 tax effort. |
| The local school portion is "up by more than $650,000" (P6.1) | Correct: the town's page shows $659,733 more for local schools. That is the Kensington School District and Kensington's share of the cooperative together; the town's page does not split it. |
| How much goes to KES against the cooperative (P6.2) | In 2025, 54.2% of the local school tax went to the Kensington School District and 45.8% to the cooperative (**derived**). No source found splits the 2026 figure. |
| Enrollment is flat or small but the budget keeps climbing "every town meeting" (P6.3) | Partly right. Resident students in kindergarten to grade 5 were 125 in 2014-15 and 134 in 2025-26, while the Kensington School District's part of the local school tax rose 76.4%… |
| The rate is lower than Exeter's or Stratham's (P9.2) | Half right. Kensington's 2026 rate ($14.73) is lower than Exeter's ($19.54) but $0.23 higher than Stratham's ($14.50); in 2025 it was $14.28 against Exeter's $18.76 and Stratham's $13.52.… |
| A voter must attend "both the Kensington deliberative session and the Exeter co-op meeting" (P10.3) | Partly right. Each district holds a deliberative session (KES on February 3, 2026; the cooperative on February 4 at Exeter High), but attending either is optional. Both districts' articles… |
| A renter may be affected by the rate and may or may not vote at the deliberative session (P15.1) | Tax bills go to the property owner (July 1 and December 1); whether rent rises is a landlord's choice, and studies (Concord file) put the share passed on at about 15% to 50%. A renter who… |
| "Six separate school boards plus a co-op board" (P15.3) | Correct as a count: six town school boards plus the cooperative board make seven. The SAU 16 Joint Board is not another board; it is all members of the seven boards together. |
| The share is based on "how many kids we send or our town's property values" (P20.1) | The formula is in the cooperative's articles of agreement, which were not found. Kensington's share of cooperative taxes tracks its share of grade 6-12 students more closely than its share… |
| SAU 16's superintendent and central office costs "went up again" (P20.2) | Not for FY2027: SAU 16's approved budget ($3,425,176.29) and the districts' assessments ($3,214,722) are unchanged from FY2026. Kensington's own assessment rose 5.44% ($5,903.83) because… |
| Kensington has "one school board rep" (P20.2) | Not exactly. All three Kensington School Board members sit on the SAU 16 Joint Board, where each district has 3 votes (Kensington 3 of 21); Kensington also has one of the cooperative… |
| The town's population "stays around 2,100" (P20.3) | Consistent with the town's own figures: 2,124 (2010 Census) and 2,106 (2013) in the 2025 Town Report. The site's Census estimate for 2020-2024 is 2,009 (margin of error 243). |
| A "big building renovation bond" may be coming (P20.3) | None has been proposed. KES's 2026 boiler replacement was paid without a bond. A consultant sketched about $2 million of further work as a possible bond on November 3, 2026; the board has… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Library, district-practices.md `budget-form-and-vote-dates` fact 70 (Kensington):** consistent. This file adds the March 10, 2026 results (budget and contract rejected) and the default budget.

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.sau16.org (4), www.education.nh.gov (3), drive.google.com (3), profiles.doe.mass.edu (2), canva.link (2), aa.usno.navy.mil (1), sau16.org (1), docs.google.com (1), acrobat.adobe.com (1), www.canva.com (1), vimeo.com (1), education.nh.gov (1), sites.google.com (1), www.facebook.com (1). Not yet opened in a browser.
