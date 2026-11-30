# Fitzwilliam: Research for Ask NH Education Facts

Cited facts and figures for answering Fitzwilliam, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Fitzwilliam's students attend the Dr. George S. Emerson Elementary School in town (the questions say Emerson, on Rhododendron Road), then Monadnock Regional Middle and High School in Swanzey (grades 7–12), all in the Monadnock Regional School District (SAU 93, six towns), with the Cheshire Career Center at Keene High for career programs.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `emerson-and-families.md` | Emerson's Hours, After-School Care and Absence Rules; Emerson's Buses, the Library Bus and High School Pickup Times From…; How Emerson and the District Reach Families; Emerson's Classes: Grade Groupings, Kindergarten Size, Aides and…; Emerson's Curriculum, Grade-Level Standards and Extra Help; Emerson's State Test Results Compared With the State; Why Small Schools' Results Are Hard to Compare (Emerson's Numbers); Emerson's Preschool; Kindergarten Day Length: Emerson | 20 | 74 | 1 | 14 MB |
| `emerson-support-and-monadnock-middle-from-fitzwilliam.md` | Fitzwilliam's Students at Monadnock Regional Middle High School and…; Emerson's Grade Groupings and Class Sizes at the Middle High School; Arrival, Illness Dismissal and Absence Calls at the Middle School; Fitzwilliam's Morning Buses to Monadnock Regional Middle High…; Counselors, the Nurse and Check-Ins in the Middle School Grades; Special Education at Emerson and the Handoff to the Middle High School; Arts & Letters and 95 Percent: Emerson's and the Middle School's…; Spanish in Grades 7 and 8 and at Monadnock… | 11 | 50 | 2 | 31 MB |
| `monadnock-high-and-career-center-from-fitzwilliam.md` | The Cheshire Career Center From Fitzwilliam: Applying, Horticulture…; Buses to Monadnock Regional High From Fitzwilliam, Late Buses and…; Student Parking at Monadnock Regional High; Hallways and Bullying Procedures at Monadnock Regional High; Where Monadnock Regional's Students Come From; Monadnock Regional High: STEM, Clubs, Music, College Credit Prices,…; A 2025 Preview of Possible Cuts to Electives at Monadnock Regional…; Seeing Grades and Missing Work at Monadnock Regional High; State Rules on Credit for… | 12 | 49 | 3 | 11 MB |
| `money-and-governance.md` | Tuition to Keene or ConVal; Why the bill climbs; Default budget; Closing Emerson; March voting | 15 | 46 | 4 | 5.1 MB |
| **Total** | | **58** | **219** | **10** | **61 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.23 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Fitzwilliam"`): 219 facts, 10 tables, 10 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 42 partial, 18 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Monadnock Regional 156, town Fitzwilliam 34, (no place) 9, district Keene 6, town Keene 2, district Contoocook Valley 1, district Fall Mountain Regional 1.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 61 MB; each is under 100 MB.
- **Quotes:** 512 of 545 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Monadnock Regional Middle High School's 2026-27 handbook says students who do not live in one of the six district towns… (`money-and-governance.md` fact 1) | `raw/money/mrsd/mrmhs-handbook-2026-27-jfab-excerpt.txt`: every figure in the fact found in the saved copy |
  | Fitzwilliam's Department of Public Works page says the town has 48.6 miles of paved and gravel roads, about 10.5 miles o… (`emerson-and-families.md` fact 1) | `raw/elementary/fitzwilliam-department-of-public-works.txt`: every figure in the fact found in the saved copy |
  | After the February 1, 2025 deliberative session cut Article One, the operating budget, to $36,000,000, Monadnock Regiona… (`money-and-governance.md` fact 1) | `raw/money/minutes/mrsd-board-2025-02-04-minutes-excerpt.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 22 facts have every figure there; 8 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 47 derived facts were skipped.
- **Done in review:** two home-stop house numbers (and three raw copies' stops) were removed from Swanzey's table and raw bus sheets, which this file's agent flagged.

## Premises checked

| Question says | What the sources show |
|---|---|
| Welding is a Career Center program (P2.1) | Not a Career Center program. The CCC's 2026-27 catalog, its 2027-28 enrollment form and its program pages have no welding course; Monadnock Regional High teaches Introduction to Welding… |
| The district covers the bus over from Monadnock (P2.1) | Not confirmed. The CCC's pathway guide says students attend with no cost for transportation, and state rules reimburse sending districts, but the district's bus page and the 2026-27 MRMHS… |
| A 40-minute round trip to Swanzey (P2.3) | About right for a car: 15.2 miles and about 22 minutes each way from Emerson School to MRMHS, about 45 minutes round trip with no stops (derived, table fitzwilliam_drive_distances_derived). |
| There is a late bus after sports or extra help (P2.3) | Partly. A late bus leaves MRMHS at 4:00 p.m. Monday, Tuesday and Thursday for help, clubs and athletics, but no late-bus route list is posted, and the athlete handbook expects parents to… |
| Advanced STEM may have to be taken online or at Keene State (P6.1) | Not required by the catalog: MRHS lists AP Calculus, AP Statistics, AP Chemistry and AP Physics 1 in the building (school-programs-after-grade-6 2). Online and Keene State options also… |
| Monadnock offers dual enrollment through River Valley or Keene State (P12.2) | Right: River Valley is the college whose coordinator serves MRHS, and Keene State's Accelerated High School Program is separate (Swanzey file school-programs-after-grade-6 4–6); River… |
| Free or cheap college credit while at Monadnock (P16.2) | Yes, in several forms and prices (table below); the free ones are two River Valley courses a year and up to 8 Keene State credits for CCC completers with a B average. |
| The district tracks where graduates end up (P16.3) | Partly. MRMHS's school profile reports "Follow-up of Graduates" for each class from 2014 to 2024, but for the whole class, not by town (Swanzey file high-school-outcomes 1;… |
| There are ag-science, forestry or FFA programs at Monadnock or the Career Center (P17.3) | At the Career Center, yes in part: Horticulture has an FFA club, and a forestry technician credential goes with its landscape course; Animal Science is Fall Mountain's program. Monadnock… |
| Art, digital media and design are at risk in budget cuts (P18.3) | Can't be shown either way. A February 2025 preview of possible cuts named "elective positions to 50%" at MRMHS, and the count of arts courses listed fell from 19 (2023-24) to 16 (2026-27),… |
| The school didn't teach personal finance or small business (P20.3) | The catalogs for 2021-22 through 2023-24, the years a 2024 graduate attended, list Personal Finance (grades 9–12) and Introduction to Business (grades 9–10, with small business management… |
| Fitzwilliam kids could pay tuition to Keene or ConVal, or are "locked into SAU #93" (P3.3) | Not locked in, but not automatic. State law lets a parent apply to another district, which decides and may charge tuition (library change-of-school-assignment fact 9); the district of… |
| "about 150 kids at Emerson" (P4.1) | Right: 147 students from the six towns on October 1, 2025 (163 with preschool and tuition students), 149 in the site's 2024-25 count, 168 in September 2026 with 10 Troy preschoolers. But… |
| Cutler's closing and Mt. Caesar's expansion should bring "real savings" (P4.2) | Not shown. The business administrator said there are "the same number of students needing the same staff" and the one saving is an avoided boiler (Swanzey's district-budget-and-cost fact… |
| A new school tax cap will affect "our Fitzwilliam ballot next spring" (P4.3) | Right in part. The cap passed district-wide (Fitzwilliam 66.8% yes, unofficial; 61.2% across the district) and limits the district's 2027-28 levy, which Fitzwilliam voters will see on the… |
| The district is "renovating elementary schools and closing Cutler" and may close Emerson (P9.2) | Renovating and Cutler: right. Emerson was renovated (toured November 2025). No proposal to close it was found, and since October 8, 2026 a closure needs a vote in all six towns, with… |
| The budget could be "voted down again" and a default cuts art, music or kindergarten aides (P10.2) | It was defeated once in the six votes from 2021 to 2026 (March 2025), not repeatedly. The default is a formula amount, and in 2026 it is higher than the proposed budget. The 2025 cut lists… |
| An EFA is "strictly income-based" (P12.1) | No. Since June 10, 2025 there is no income limit (library efa-eligibility-and-cap fact 1). For 2026-27 the 12,500 cap was reached by August 13, 2026, and priority groups (including income… |
| Fitzwilliam's share "feels so high" against Rindge (P12.3) | Per student, yes: about $24,065 of local school tax in 2025-26 against $20,628 in Rindge (**derived**). Fitzwilliam's share of the six towns' local school tax is 25.6%, though Rindge's… |
| "Teacher contracts and turnover" are discussed at deliberative sessions (P14.2) | Contracts yes (the 2025 teachers' contract passed 1,861 to 1,063). On turnover, the superintendent said in February 2025 "We will not be able to keep staff" and in March 2026 "staff are… |
| Ratings and test scores at Emerson and Monadnock affect home values (P19.1) | The sources give the ratings (GreatSchools: Emerson 6 of 10, middle school 3, high school 6) and Fitzwilliam's sales (30 sales, median $392,000, down 4.0%), not a measured effect for… |
| A March vote at Town Hall, and an online view of the February session (P19.2) | Vote: right (Town Hall, 11 a.m. to 7 p.m. in 2026). No video or audio of the deliberative session is posted on the 2025 or 2026 pages, only minutes and slides; absentee ballots are by… |
| Enrollment is "dropping across rural New Hampshire" and the district needs a five-year plan (P19.3) | Fitzwilliam's own resident students are not falling (246 in 2014-15, 248 in 2025-26); the six towns' total is flat (1,668 to 1,623), with Troy down and Gilsum up. No five-year plan or… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Swanzey's file (`support-daily-life-and-choices.md`) and the Swanzey research:** its Summary says no source found measures vaping at MRMHS or shows vape detectors; the board minutes of September 1, 2026 say "J. Rathbun explained that we have vap sensors" and that hall monitors "would cost $17.00 to $20.00 an hour to monitor the bathrooms" (raw/money/minutes/mrsd-board-2026-09-01.txt in the Swanzey research, lines…
- **Swanzey file `high-school-and-career-center.md` (Not retrieved):** the MRMHS student parking page it couldn't open (HTTP 429) was read here and is dated 2024-25 (high-school-student-parking 1). The ELO page's link to Next Steps NH now returns HTTP 404. The 2021-22 through 2025-26 catalogs it didn't look for are posted on the Program of Studies page and are used in school-programs-after-grade-6 13–14.
- **Keene file `choices-and-adult-learning.md`, adult-education-and-workforce-training 14:** its note that KCE's Introduction to Welding and Skilled Trade Pre-Apprenticeship links returned HTTP 404 is partly filled in here: the product pages at keenecommunityed.org/product/ work (adult-education-and-workforce-training 1–2).
- **Keene file `middle-high-and-career-center.md`, cte-center-programs 5 and table keene_ccc_programs_2026_27:** the CCC's own catalog gives Fall Mountain's Animal Science for grades 10–12 (the Keene file reads the catalog's grid as grades 9–12); the CCC's 2027-28 enrollment form has no Animal Science, Digital Design, JROTC or TV and Film choice (cte-center-programs 4).

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.mrsd.org (5), go.boarddocs.com (4), www.facebook.com (3), www.nhes.nh.gov (2), my.doe.nh.gov (1), dot.nh.gov (1), emerson.mrsd.org (1), fitzrec.eventbrite.com (1), education.nh.gov (1), emerson.mrsd.org, (1), mrmhs.mrsd.org, (1), app.smore.com (1), sites.google.com (1), www.mwcc.edu (1). Not yet opened in a browser. Browser pass November 29, 2026: opened in Chrome; BoardDocs, iPlatform, the NHES office page and Eventbrite were read (see each file's Not retrieved).
