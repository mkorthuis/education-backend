# Sutton: Research for Ask NH Education Facts

Cited facts and figures for answering Sutton, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 5 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Sutton's students attend Sutton Central Elementary School (kindergarten to grade 5, with multi-grade classrooms) in the Kearsarge Regional School District (SAU 65), then Kearsarge Regional Middle School (grades 6–8) and Kearsarge Regional High School (grades 9–12), both in North Sutton, with the Concord Regional Technical Center for career programs.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `closing-sutton-central.md` | The petition and the law; Voting in person; The savings and the repairs; If it fails, and the long-term plan; The building; The children and the schools they'd go to; The board's listening; Older residents and the town; Research | 13 | 62 | 5 | 2.1 MB |
| `kearsarge-middle-and-high-from-sutton.md` | When the Day Starts at Kearsarge Middle and High, and What Happens…; Late Bus Stops in Sutton, Morning Pickups and the Two-Tier Buses; After-School Care for a Middle Schooler in and Near Sutton; Free and Reduced-Price Lunch at Kearsarge Middle and High; Grading, Retakes and Math Help at Kearsarge Middle; Computer Science, Robotics and Engineering at Kearsarge High; Early College Credits, Math, the Grade 11 Test and the Move to…; Engineering and Welding at the Concord Career Center, and the Drive…; Proctor Academy… | 11 | 35 | 2 | 3.5 MB |
| `money-and-governance.md` | Sutton's share and tax bill; Savings from closing Sutton Central; Police, fire and plowing; The $27,000 cap and cost per pupil; Open enrollment article; Staff, budget growth and sources | 7 | 52 | 5 | 9.2 MB |
| `sutton-central-and-families.md` | Sutton Central's School Day and Early Arrival; Sutton's Elementary Bus Route, the Loops, Stops and Delays; How Closing and Delay Notices Reach Sutton Central Families; Where Sutton's Children Attend and Where They Would Go; Multi-Grade Classrooms and Staff at Sutton Central; Kindergarten Entry Age at Sutton Central; Kindergarten's School Day at Sutton Central; Preschool for Sutton's Children (Kearsarge Regional Preschool at…; Recess, Outdoor Time and Sports at Sutton Central | 13 | 44 | 1 | 0.3 MB |
| `sutton-curriculum-support-and-choices.md` | Special Education Staff, Services and Who to Call at SAU 65; Sutton Central's Multi-Grade Classes, Enrollment and Staff; Sutton Central's Learning Targets and the District's Literacy Plan; New Chromebooks for First Graders; Enrichment, Gifted Plans and the Arts Staff at Sutton Central; Homeschool and EFA Students at Sutton Central and the Middle School; Sutton Central's Fifth Graders and Grade 6; Registering a Child at Sutton Central or Kearsarge Middle School; Reading and Math Results at Sutton Central, the… | 10 | 41 | 1 | 0.2 MB |
| **Total** | | **54** | **234** | **14** | **15 MB** |

`brief.md` is the brief the research agents worked from. 5 agents (Sonnet) used about 2.7 million tokens.

## Checks

- **Parser:** all 5 files pass the backend's parser (`tools/check_mine.sh "Sutton"`): 234 facts, 14 tables, 14 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 37 partial, 23 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Kearsarge Regional 174, town Sutton 43, (no place) 12, sau 65 2, district Concord 1, town New London 1, town Sunapee 1.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 5 total 15 MB; each is under 100 MB.
- **Quotes:** 722 of 755 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Bradford Newbury Sutton Youth Sports, a New Hampshire non-profit, says it offers baseball, softball, soccer and skiing,… (`kearsarge-middle-and-high-from-sutton.md` fact 2) | `raw/high/bnsys-home.txt`: every figure in the fact found in the saved copy |
  | Before the December 5 meeting the superintendent was "in talks with town clerks and law enforcement" (October 8) and had… (`closing-sutton-central.md` fact 1) | `raw/closure/board/8_october_2026-minutes_approved.txt`: every figure in the fact found in the saved copy |
  | The superintendent told Sutton's Select Board on October 12, 2026 that the school's staff is about 13.5 full-time equiva… (`money-and-governance.md` fact 7) | `raw/money/town/sutton-select-board-minutes-2026-10-12-excerpt.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 46 facts have every figure there; 10 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 58 derived facts were skipped.
- **Vote date:** the December 5, 2026 vote on closing Sutton Central was held after the files were gathered (November 29). Voters rejected closing (unofficial, reported by NHPR); the files were updated on December 8, 2026 to say so, and the result and what stays open are in `closing-sutton-central.md` (district-consolidation-history 18-19). The district's official notice of the result and the meeting's minutes were not read.

## Premises checked

| Question says | What the sources show |
|---|---|
| The high school starts at 7:20 (P2.1) | **Not quite.** KRHS's doors open at 7:20 a.m., the first bell rings at 7:35 and the day ends at 2:15 (August 2025 newsletter); in 2024-25 students had to be in first period by 7:45. KRMS's… |
| A late bus drops a student "near our road" (P2.3) | **No.** Late buses stop only at public places, no more than three a run. Three stops are in Sutton: the Sutton Volunteer Fire Department in North Sutton (4:51 p.m.), Pillsbury Memorial… |
| Kids get judged for using free or reduced-price lunch (P8.3) | **The district's own papers say they go through the same checkout** as everyone and may take a full meal from any station; what students feel can't be told from them (district-meals 2). |
| "Running Start" credits (P11.1) | The program is now called **Early College**; KRHS's 2026-27 book marks nine courses "EC," two a year are free and each extra one costs $150 (school-programs-after-grade-6 1). |
| State math proficiency is "low" (P11.2) | **Lower than reading, but above the state.** In 2026, 36% of KRHS grade 11 students were proficient in math against 30% statewide, and 67% in reading and writing against 62%… |
| A 5:45 a.m. bus (P11.3) | **No 2026-27 route sheet shows one.** The earliest first pickup on the 14 secondary sheets read is 6:02 a.m. (Springfield); on the routes named for Sutton it is 6:33 to 6:40, and the last… |
| AP and computer science "actually running" (P15.3) | The Program of Studies shows what is **offered**, not what has enough students: the school reserves the right to cancel any class for staffing, under-enrollment, schedule or budget… |
| A 90-student school to a 410-student one (P18.2) | **About right.** Sutton Central had 88 students in 2024-25 (principal's report; the site's data say 87) and KRMS "about 420" (principal's report; the site's data say 410 in 2024-25 and 424… |
| The middle school's fields and gym are "locked down" (P18.3) | **Not by the district's rules**: its building use procedure lets school groups, town groups and in-district non-profits use gyms and fields free of charge by application, with limits on… |
| Sutton pays extra for police, fire and snowplowing for all seven towns (P3.2) | **Partly supported, and not measured in any source.** In 2024, 18% of Sutton's police calls came from the high school, middle school and Sutton Central; Kearsarge's schools pay no property… |
| Closing Sutton Central will save taxpayers money (P3.1) | **Not settled.** The superintendent estimates $1.7 million a year in building and staffing costs; the Facilities "B" committee used $2,625,296; the district's handout says its figures are… |
| The district rejected a $27,000 per-student cap (P7.2) | **Voters rejected it, not the district.** At the January 4, 2025 deliberative session voters turned down a petition by 35 residents, 1,435 to 113. Its $27,000 was set against $32,566 spent… |
| The school board is proposing something to vote on December 5 (P7.3) | **The December 5 meeting was on a citizens' petition under HB 1374**, received October 8, 2026, not a board proposal. The board's own September 3 and October 22 votes set a separate… |
| An open enrollment warrant article is coming up (P16.1) | **It was decided in January.** Article 6 passed by paper ballot at the January 10, 2026 deliberative session and was not on the March ballot. It lets up to 30 outside students attend… |
| School taxes are higher in Sutton than in Warner or Bradford (P17.1) | **Not against Warner.** In 2025 Sutton's two school lines were $9.94 per $1,000, Warner's $10.30 and Bradford's $8.80 (derived from the site's DRA data). The district's January 2026… |
| Enrollment has been shrinking (P16.2) | **Yes.** The district's students fell from 1,801 (2015-16) to 1,668 (2024-25) in the site's data; Sutton's resident students fell from 296 (2014-15) to 247 (2025-26). The budget rose 30.0%… |
| Teachers are leaving SAU 65 (P12.3) | **No turnover rate is published.** Federal 2023-24 counts show all 12 Sutton Central teachers had taught there the year before, against 83.7% across the district's schools; the… |
| Sutton's children would go to Bradford or New London (P1.1) | The board's August 6, 2026 direction named New London Elementary (New London's file, district-attendance-zones-and-transfers 3); no source names Bradford for Sutton's elementary children.… |
| A 22-child class at a bigger school (P1.2) | Not found. Sutton Central's grades 2–5 have been multi-grade since 2025–26, with about 11 to 14 children per class (derived, district-classrooms-and-staff 3). The superintendent said most… |
| A 24-hour notice for drop-off before 8:30 (P1.3) | True for earlier years: the 2024–25 handbook asked for 24 hours' notice before a non-routine arrival before 8:30 a.m., and the 2023–24 one before 7:40 a.m. The 2025–26 handbook (updated… |
| No public preschool in Sutton (P4.1) | True: the district's preschools are in New London and Bradford; Sutton's children are assigned to Bradford's. The sources don't say why (district-preschool 1). |
| The Kearsarge preschool is full and runs Tuesday through Friday (P4.2) | True: the district posted on March 2, 2026 that all 2026–27 places were filled (2027–28 applications open in January 2027), and classes meet Tuesday to Friday; Monday is offered only to… |
| A full-day preschool lottery (P4.3) | True: full days go to "a limited number" of children by lottery; $400 a month, or $450 with Mondays; the number of places and applicants isn't posted (district-preschool 2–3). |
| Buses on rutted dirt roads (P5.1) | More than half of Sutton's 64 miles of town roads are gravel. Bus 12's elementary trip runs mostly along Route 114 with stops at side-road corners. Sutton's ordinance sets a 6-ton mud… |
| Five by September 30 "with no exceptions" (P13.1) | The cutoff is right (five on or before September 30), but the district's policy allows an early-entry request for a child who turns five between October 1 and December 31, after an… |
| K–5 children "stuck inside at desks" (P13.2) | Not found: 20 minutes of all-school recess a day, outdoor recess "all year long," PE twice a week, an outdoor classroom and garden (district-pe-outdoor-and-athletics 1–2). |
| Why not wait in the front loop at pickup (P14.1) | The front loop is the bus loop; cars use the car loop behind the school, with the gate opening at 3:10 and families in line by 3:15 (district-transportation 2–3). In 2023–24 kindergartners… |
| Where a two-hour delay is posted first (P14.3) | A phone message from the district, generally between 5:30 and 6:15 a.m., plus WMUR, two radio stations, the district's web page and Facebook (district-family-communication 1). Sutton… |
| Infant and toddler care in Sutton (P17.2) | None: the state's data lists one licensed program in Sutton, a school-age program (town-child-care 1). |
| Finding the bus stop for a street (P17.3) | No address lookup was found; the route sheets list stops by street and corner, and the district's Transportation Department is the contact (district-transportation 1, 4). |
| Sports or intramurals at Sutton Central (P18.1) | None found at the school; youth leagues are run by Bradford Newbury Sutton Youth Sports, and school teams start in middle school (district-pe-outdoor-and-athletics 3;… |
| Seniors volunteering without fingerprinting (P19.2) | Not supported by the sources: Sutton Central's handbook says all volunteers must be fingerprinted and complete a background check (district-volunteers-and-partners 1). |
| Two grades in one room (P20.1) | Four of the six classroom teachers teach combined grades (2–3 and 4–5), with six paraeducators and specialists in the building (district-classrooms-and-staff 1–3). What teachers' workloads… |
| If Sutton Central closes, the daughter might keep "the same special ed paraprofessional and reading… (P6.1) | Not answered by any source. Sutton Central's 2024-25 staff list shows 1 special education teacher, 6 paraprofessionals and 1 reading specialist (derived counts), but an IEP lists services,… |
| Sutton Central has "multi-grade classrooms" (P6.2) | Planned, then probably in place: the principal's report for 2024-25 says staff "planned for the implementation of multi-grade classrooms in grades 2-5 for the 2025-2026 school year." No… |
| Parents call SAU 65 when an IEP meeting is late or a service isn't happening (P6.3) | Right as a first step: the Director of Student Support Services works from SAU 65's office at 114 Cougar Court in New London, (603) 526-2051 (the 2018 manual added "ext 222"). The… |
| EFA families may take "band, art, or sports" at Sutton Central or KRMS (P10.1) | Yes since August 18, 2026 (RSA 193:1-c as changed by HB 1817), on the terms of policy JJJ, with a written request to the school's principal. At the elementary level Kearsarge's policy… |
| A homeschooler must file paperwork with SAU 65 "each year" (P10.2) | No. Since July 1, 2026 state law requires a declaration of home education only to get public school programs under RSA 193:1-c or on withdrawal from a public school, and Kearsarge's policy… |
| Returning to public school "for 6th grade" (P10.3) | The policy asks the parent to "make arrangements with the Principal for an evaluation to determine appropriate placement"; the district's registration steps and documents are in… |
| Kids may be on "Chromebooks" instead of handwriting, phonics and times tables (P14.2) | State law requires cursive and the multiplication tables by the end of grade 5 and, from July 1, 2027, explicit, systematic phonics. Kearsarge tells elementary families that Chromebooks go… |
| Sutton Central and KRMS may "just teach to the middle" (P15.1) | Not what the district describes: a three-tier K–5 enrichment program with gifted action plans runs through a district coordinator, KRMS has a WIN support-or-enrichment block, Algebra I for… |
| "Reading looks strong while math proficiency is under 50% at the middle and high school" (P15.2) | Right for the numbers: in spring 2026, 60% of KRMS students tested were proficient in reading and 48% in math, and 67% of KRHS juniors in reading and 36% in math. Both are above New… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **New London's file (`kres-new-london-and-families.md`):** its Not retrieved list says Springfield's elementary route sheets were not read. The district's naming pattern works for them: `route_41_9-18_updates.pdf` is "41 AM HS-MS Springfield to KRMS/KRHS" and `route_43_9-18_updates.pdf` has "43 AM ES Springfield to NLES," under https://www.kearsarge.org/sites/g/files/vyhlif731/f/pages/. Also, the library's…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.kearsarge.org (24), suttonnh.gov (3), sites.google.com (2), www.suttonnh.gov (1), www.revenue.nh.gov (1), www.sutton-nh.org (1), scholars.unh.edu (1), www.suttonfreelibrary.com (1), www.donorschoose.org (1), neasc.org (1). **Browser pass, November 29, 2026 (Chrome):** 16 facts added from kearsarge.org pages that refused the agents. Policies: JG (elementary placement; East Sutton, Birch Road, Rowell Hill and Summit Road children are placed with Warner's and New London's schools), JEB (kindergarten at five by September 30; early entry only with a 98th-percentile evaluation), GBCD/IJOC (fingerprints and a criminal records check for volunteers), JJJ, EBCD and EEAJ. Pages: Sutton Central's About page (8:45 to 3:15; the arts schedule), its Multi-Grade Education page (the district's own reasons), School Cancellation and the transportation page. Board and money: the November 19 agenda (a first bond hearing for the 2027 warrant; the SAU budget of $3,085,975), the December 3 agenda (communication at the December 5 hearing; the next meeting December 10), the Facilities Decision Center (the New London boiler proposal; no school authorized for closure), the SAU 65 Article 2 report (Sutton's share $394,079 against $363,745) and the 2027 voter page (election March 9, 2027). The December 5 vote is still ahead, and the November 19 minutes were not posted. Not read: the news page, the Hanover Research report, the estimator report, the building use application, Course Registration 2026-2027, the meals pages, the Parent Email pages, the town's own pages and annual-report PDFs (bot check or PDF), and Google sign-in pages.
