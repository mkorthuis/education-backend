# Lincoln: Research for Ask NH Education Facts

Cited facts and figures for answering Lincoln, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 5 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Lincoln's students attend the Lincoln-Woodstock Cooperative School District (SAU 68, called Lin-Wood), shared with Woodstock: Lin-Wood Public School's elementary (kindergarten to grade 5), middle (grades 6–8) and high (grades 9–12) schools, all at 72 Linwood Drive in Lincoln. The district runs kindergarten to grade 12 and sends no regular grades elsewhere; the questions ask about career programs at Plymouth or Littleton, online courses through VLACS, and college credit.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `lin-wood-day-buses-and-buildings.md` | Lin-Wood's Buildings: Two Buildings on One Campus, Their Ages and…; The Old Woodstock-Area Schools and the Cooperative District; Grades 6 to 12 Share One Building; Counseling, Social Work, Wellness Policies and Homeless-Student…; Lin-Wood's School Resource Officer; Bullying and Bus Conduct Policies Listed in Lin-Wood's Policy Index; Lin-Wood's Phone Policy; How Lin-Wood Sends Emergency Messages; Attendance and Trip Policies Listed in the Index | 13 | 63 | 2 | 0.1 MB |
| `lin-wood-elementary-and-families.md` | Preschool at Lin-Wood; Kindergarten Entry Age Cutoff by District; Kindergarten Registration by District; Counseling, Guardians and Enrollment Documents; Residence in Lincoln or Woodstock, Moving and Proof; Classroom Groupings, Class Sizes and the Multi-Age Study; A Robotics Club at the Elementary School; How the District Reaches Families; Who May Pick Up a Child | 17 | 62 | 2 | 1.0 MB |
| `lin-wood-middle-high-and-career.md` | Lin-Wood's AP Courses, Early College, ELOs and Transcripts; VLACS, New Hampshire's Online Public Charter School; Career Centers in Plymouth and Littleton for Lin-Wood Students; ApprenticeshipNH's High School Program and Lin-Wood; Lin-Wood's NHIAA Teams, Divisions and Co-ops, 2026-27; Where Lin-Wood's Attendance and Travel Rules Are; Lin-Wood Counseling and College Help; Lin-Wood High's Graduates, Class Sizes and Test Results; Scholarships for Lin-Wood Seniors | 11 | 41 | 5 | 6.2 MB |
| `lin-wood-support-choices-and-adults.md` | Lin-Wood Special Education: Registration Questions, Board Reports…; English Learners at Lin-Wood: Home Language Survey and Counts; Translated Notices at Enrollment; Homeschooled and EFA Students at Lin-Wood; Open Enrollment and Students Leaving or Joining Lin-Wood; Charter, EFA Provider and Homeschool Options Near Lincoln; Adult Learning, Trades Training and Grants for Lincoln and Woodstock…; Lin-Wood Beside Its Neighbors; Lin-Wood Paraprofessionals' Contract | 10 | 43 | 4 | 4.9 MB |
| `money-and-governance.md` | The 65/35 split is real and fixed.; Why the budget rises.; Lincoln's low rate.; Woodstock's rate. | 8 | 49 | 8 | 0.3 MB |
| **Total** | | **59** | **258** | **21** | **12 MB** |

`brief.md` is the brief the research agents worked from. 5 agents (Sonnet) used about 2.61 million tokens.

## Checks

- **Parser:** all 5 files pass the backend's parser (`tools/check_mine.sh "Lincoln"`): 258 facts, 21 tables, 21 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 37 partial, 23 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Lincoln-Woodstock Cooperative 212, town Lincoln 41, (no place) 5.
- **Pending facts:** 1 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 5 total 12 MB; each is under 100 MB.
- **Quotes:** 582 of 604 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | The Lincoln-Woodstock Recreation Department's Financial Assistance Application lets a family ask for help with a program… (`lin-wood-elementary-and-families.md` fact 5) | `raw/elementary/lincoln-friends-of-rec-financial-assistance-application.txt`: every figure in the fact found in the saved copy |
  | Lincoln's audited financial report for 2024 says housing development, 'primarily upscale residential,' added $46 million… (`money-and-governance.md` fact 2) | `raw/money/town-reports/lincoln-2025-annual-report-excerpts.txt`: every figure in the fact found in the saved copy |
  | The Town of Lincoln's assessing record for 115 Main Street lists the owner as Linwood Medical Center (mailing address P.… (`lin-wood-day-buses-and-buildings.md` fact 1) | `raw/day/lincoln-assessing-115-main-street-vision.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 62 facts have every figure there; 1 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 48 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| A tiny school may have its own speech and occupational therapists, or contract them (P6.1) | **Not settled.** The district's registration form lists speech therapy, occupational therapy, physical therapy, para support, a resource room and a self-contained room among services a… |
| The choice is adult education "locally" or driving to Plymouth (P8.1) | **Partly right.** NH Adult Education lists no program in Lincoln or Woodstock and none run by SAU 68. Above the Notch in Littleton names Lincoln and Woodstock among 23 towns it serves;… |
| "GED" prep (P8.1) | **The New Hampshire test is the HiSET.** Pemi-Baker's page says "In 2014 the HiSET replaced the GED in New Hampshire" (adult-education-and-workforce-training 5). |
| An EFA "locks us into state testing" (P9.2) | **No.** The EFA agreement asks for a yearly record by one of three means: a nationally standardized test, the statewide assessment, or a portfolio evaluated by a certified teacher or a… |
| Lin-Wood is "the only public option" (P13.3) | **Mostly.** Lin-Wood runs kindergarten to grade 12 and the site records no tuition or area agreement sending its students elsewhere (district-attendance-zones-and-transfers 4). Voters made… |
| A homeschooled 9th grader can enter "without making him repeat a grade" (Woodstock P13.3) | **Not settled.** Lin-Wood's policy JG (Assignment of Students to Classes and Grade Level, revised September 2025) governs placement, but its text was blocked (district-homeschool-access… |
| The district has had trouble keeping paraprofessionals (Woodstock P14.3) | **Not found.** No vacancy count or shortage statement was readable. The 2026 support staff agreement raised the paraprofessional starting rate to $20.50 an hour for 2026-27… |
| Lincoln pays 65% and Woodstock 35% (P2.1 (Woodstock P4.3)) | Correct. The financial manager called the formula "Lincoln 65% and Woodstock 35%", and the 2025 sheets give 64.96% and 35.04% (district-tax-and-state-aid facts 1, 2, 3). The site's… |
| "Around 225 kids in the whole K-12 building" (P2.2) | About right: 241 students in the district's three schools on October 1, 2024 and 219 resident students of the two towns in 2025-26 (site data; district-budget-and-cost fact 7). |
| The budget "keeps going up every March" (P2.2) | Yes in the years the sources show: 2026-27 is about 5.4% above 2025-26, the 2025 meeting approved about a $574,000 rise, and cost per pupil rose from $20,553 to $36,078 between FY2016 and… |
| A lower school tax rate than "towns down south" (P5.1) | Correct: Lincoln's local school rate is $2.84 against a $9.73 median for 237 towns, and its total rate $12.66 against $16.89 (district-tax-and-state-aid facts 8, 9). Whether that is… |
| Lincoln may send state education tax money to Concord (P5.2) | It doesn't: the 2025 sheet shows $2,256,065 "locally retained" and $0 not retained (district-tax-and-state-aid facts 12, 13). |
| Lincoln and Woodstock are "one single K-12 school" (P19.2) | One campus and one district, but the district's site lists an Elementary, a Middle and a High School and the state counts three schools, all at 72 Linwood Drive; the minutes place the… |
| Woodstock's school tax rate is higher than Lincoln's (Woodstock P4.1) | The local school rate is higher ($4.24 against $2.84 in 2025; $7.21 against $2.48 in 2024), but Woodstock's 2025 total rate ($12.37) is below Lincoln's ($12.66) after its 2025 revaluation… |
| A "$10 million-plus" school budget voted at "Town Meeting" (Woodstock P12.1) | The 2026-27 operating budget is $10,346,163 (the support staff contract, reserves and trust fund transfers are separate articles), and it is voted at the separate school district meeting… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Plymouth's file (cte-center-programs, prhs-and-career-center.md):** its Career & Technical page says programs are open to "any Plymouth Regional High School students," while a 2000 policy gives Lin-Wood 8% of seats; a call to the center director, (603) 536-1444 extension 2053, would settle whether Lin-Wood students attend today.

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.lin-wood.org (50), scholars.unh.edu (4), www.education.nh.gov (4), www.lincolnnh.gov (4), www.woodstocknh.gov (2), nh.gov (2), schoolsafetyresources.nh.gov (1), www.lincolnnhpd.gov (1), www.guidestar.org (1), linwood.recdesk.com (1), www.facebook.com (1), sites.google.com (1), westernwhitemtns.com (1), vlacs.my.site.com (1). Chrome pass, December 5, 2026 (one Sonnet agent for Lincoln, Woodstock, Lisbon and Milan): 66 facts added, seven older statements that said a policy text was not read edited, and the coverage rows redone (23 questions now covered fully, 37 partly, none missing; it was 15, 41 and 3). lin-wood.org opens in Chrome, and its document links resolve to PDFs on resources.finalsite.net that curl can fetch (scanned ones were read with macOS text recognition). Added: closing and two-hour-delay rules, the phone ban, bus rules, the handbook calendar and attendance rules, meal prices and the charging policy, teacher salary steps and health terms, the funding formula history, building loans, contracted therapy, ESOL staff and the homeless-student policy. The Transportation, Nursing and school pages say only "Coming Soon!", the EEABA drop-off policy answers "Cannot locate physical file", and /forms and /sro are 404. The handbook says "credit will not be extended" while policy EF-R says no student is turned away; both are noted. Page 11 of the annual report (a list of individual employees' names with wages) was left out of the raw copy. Still open: NH DOE's CEP qualifying lists and NH DOT's winter policy (PDFs Chrome cannot read), the State Board minutes for January and April 2025, the scholars.unh.edu annual reports, NHIAA's script-loaded school list and Bath's Drive minutes folders.
