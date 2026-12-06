# Bennington: Research for Ask NH Education Facts

Cited facts and figures for answering Bennington, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Bennington is one of nine towns in the Contoocook Valley School District (ConVal, SAU 1). The district runs Pierce School in Bennington (kindergarten to grade 4; the site calls it Pierce Elementary School), Great Brook School in Antrim (grades 5–8, where Bennington's older students go), South Meadow School in Peterborough (grades 5–8, for other towns) and ConVal Regional High School in Peterborough (grades 9–12) with the Region 14 Applied Technology Center.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `buses-and-great-brook-from-bennington.md` | Bennington's Buses to Great Brook and ConVal High, the Late Bus and…; Which Great Brook or South Meadow, and Where Bennington's Buses End; Great Brook's Arrival Rules, the Three Buildings' Calendars and Snow…; Internet at School, Chromebooks and Homework; Home Internet for Bennington Students; Extra Reading Help at Great Brook; Therapy Staff at Pierce, the Move of an IEP to Great Brook and…; English Learners and How Diverse Great Brook and ConVal High Are; Fifth-Grade Sections at Great Brook | 13 | 34 | 5 | 0.3 MB |
| `conval-high-and-region-14-from-bennington.md` | Region 14 From Bennington: Shop, Welding, Health Careers,…; ConVal High's AP, Early College Cost, Practical-Life Courses, Health…; ConVal High's Results Beside the State's, and Who Attends; Counselors, Suicide Prevention Lessons, 504 Plans and Mental Health…; ConVal High's Athletic Fee Caps for Families; ConVal's Vocational Budget Lines, the 2027-28 Budget and Grants; Bennington's Estimated Share of the CTE Renovation Bond; Bennington's Scholarship Trust Funds; Evening Classes, Licenses and Jobs Near Bennington | 9 | 29 | 5 | 6.2 MB |
| `money-and-governance.md` | The tax bill; Pierce; Francestown leaving (July 2027); Seniors; The votes; Choices | 14 | 55 | 7 | 8.7 MB |
| `pierce-school-and-families.md` | Classes, Combined Grades and Staff at Pierce School; Counselor and Extended Learning at Pierce School; The Pierce School Building; Math Help, Title I and Tests at Pierce School; Specials, Music, Art and Moving Ahead in Math at Pierce School; Recess and Outdoor Learning at Pierce School; Bullying Reports and Behavior at Pierce School; Lunch and Meal Applications at Pierce School; Pierce School's Day, After-School Care and Clubs | 16 | 58 | 5 | 3.7 MB |
| **Total** | | **52** | **176** | **22** | **19 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.45 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Bennington"`): 176 facts, 22 tables, 22 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 35 partial, 24 full, 1 data only.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Contoocook Valley 99, town Bennington 76, (no place) 1.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 19 MB; each is under 100 MB.
- **Quotes:** 478 of 522 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Bennington's elderly exemption takes $25,000 off the assessed value for owners aged 65 to 74, $50,000 for ages 75 to 79… (`money-and-governance.md` fact 1) | `raw/money/town/assessing-2026-12-05.txt`: every figure in the fact found in the saved copy |
  | ConVal High's latest posted athletic participation fees are the 2025-26 schedule, because the registration page's fee li… (`conval-high-and-region-14-from-bennington.md` fact 1) | `raw/high/athletics/cvhs-participation-fees-2025-26.txt`: every figure in the fact found in the saved copy |
  | Bennington's 2025 MS-1 shows 70 veterans' credits of $500 (estimated $34,330) and 6 credits of $2,000 for total service-… (`money-and-governance.md` fact 5) | `raw/money/town/town-report-2025-extracts.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 18 facts have every figure there; 8 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 90 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| Francestown and Temple are "talking about pulling out" and Bennington could pay more, or even tuition out (P2.1, P12.2) | Francestown's withdrawal passed in March 2026 and takes effect July 2027; Temple voted in August 2025 to drop its study. ConVal's model puts Bennington's school tax up 4.47% to 10.22% (the… |
| The school bill "keeps going up" while there are fewer kids (P2.2) | Not for the school part: Bennington's local school rate was $13.40 (2024), $11.87 (2025) and $11.02 (2026) and its school tax in dollars fell in 2025 and 2026. The whole bill rose about 1%… |
| Pierce is "on the chopping block" and children would be driven to Peterborough (P4.1, P8.1) | Pierce was named in the board's December 2023 plan; the article failed (45% yes; Bennington 18%); no new proposal appears in the records read. The 2023 plan let Pierce families choose… |
| "We voted on a tax cap" (P4.2) | Two cap votes failed: the petitioned March 2025 cap (36% yes district-wide; Bennington 33%) and Question 2 on November 3, 2026 (52.9% district-wide; Bennington 58.6%, unofficial), against… |
| Seniors can get a school tax break (P4.3) | Yes, through the elderly exemption, which lowers every part of the bill, and a deferral; amounts and limits are in property-tax-relief. The town's page of the state's low-income relief… |
| EFAs "hurt" Pierce's budget (P6.2) | Not measured. 22 Bennington students had EFAs (October 2, 2026). Pierce's budget ($1,440,982, up 2.4%) is set by ConVal's voters; state aid counts students and falls with each student who… |
| "Paperwork to file with SAU #1 each year" (P6.3) | No yearly filing is required: the yearly evaluation was repealed July 1, 2026 and no declaration is needed except to use district programs or after leaving a public school. ConVal's Home… |
| The ConVal warrant comes "before Town Meeting" (P8.2) | ConVal uses a deliberative session (Tuesday, February 2, 2027, 6 p.m., ConVal High gym) and then ballot voting in each town (March 9, 2027, derived; Bennington's polls are at the Town Hall… |
| Pierce and ConVal compare with Hancock and Henniker (P12.1) | On the 2026 tests Pierce scored 64% reading and 50% math (25 to 30 tested), Hancock Elementary 74% and 61%, Henniker Community School 53% and 48%; Pierce's meal eligibility is 37.3%… |
| A different high school or a charter school (P18.3) | ConVal High is Bennington's assigned high school; public open enrollment out of the district is limited to 0%; a charter school, a private school with an EFA or the online VLACS are the… |
| The district is stable for five years (P19.1) | No source guarantees it. The Articles, the 2024 vote and the 2026 law protect Pierce; Francestown leaves in July 2027; the middle school review and the Question 2 vote in 2028 are open. |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Agent 1 (Pierce School and young families, `pierce-school-and-families.md`):** Pierce's staff directory is saved with names replaced by codes (raw/middle/staff/pierce-staff-directory-2026-12-05.txt): 26 staff, including a librarian, a Title I teacher, a school counselor, a school nurse listed as "School Nurse, Pierce," music and physical education teachers, a technology integrator, a BEST paraprofessional, and…
- **Agent 3 (money and governance, `money-and-governance.md`):** the Town of Bennington's home page links 2026 "Tax Rate Breakdown" and "Tax Rate Comparison" PDFs uploaded in November 2026 (https://townofbennington.com/wp-content/uploads/2026/11/tax-rate-breakdown-2026.pdf and https://townofbennington.com/wp-content/uploads/2026/11/tax-rate-comparison-2026.pdf), not read here (P2.2, P4.3); the home page also links a…
- **Agent 4 (ConVal High and Region 14, `conval-high-and-region-14-from-bennington.md`):** Bennington's Bus 6 is the ConVal High bus (district-transportation 2 and 5: first stop 6:35 and 35 minutes to 7:10; afternoon stops 17 to 63 minutes after the 2:20 dismissal); the SMS/CV late bus sheet's Bennington stop is in district-transportation 8; the calendar's ConVal High-only dates (November 3 PD day, June 4 career…
- **Antrim `great-brook-support-and-choices.md`:** its district-transportation 3 puts Bus 20's last timed afternoon stop at 3:02, but the sheet prints 3:08 at Mountain Road (a 3:02 stop is Paradise Drive); its district-transportation 1 says the late bus left Great Brook about 4:30, while Student Transportation of America's "GBS LATE BUS" sheet prints a 4:15 departure (both undated or from 2025); its…
- **Hancock `great-brook-support-and-choices-from-hancock.md`:** district-attendance-zones-and-transfers 3's Pierce fourth-grade count of 11 matches the October 1, 2026 report; the Bennington stop on the "SMS/CV" late bus is described in this file's district-transportation 8.
- **Francestown `grades-5-8-and-buses-from-francestown.md`:** its district-transportation 1–2 (Bus 23 meeting Bus 6 at Pierce School at 6:58 and first stopping at Pierce School at 2:26) match Bennington's Bus 6 sheet.
- **Dublin `private-schools-efas-and-special-education-choices.md`:** Crotched Mountain School is 6.4 miles and about 16 minutes by road from Pierce School (district-special-education-services 4 here), and ConVal's 2026-27 bus list includes "BUS 72 CROTCHED MNT."
- **Agent 1 (`pierce-school-and-families.md`):** the site's free and reduced-price meal data count 67 students at Pierce in 2025-26 (25 eligible, 37.3%), against 55 in 2024-25 and 56 on November 1, 2026, so the "around 70" in P1.1 and P15.1 matches 2025-26 (raw/money/data/site-reduced-lunch-schools-2025-2026.tsv). ConVal's Annual Report says Pierce runs a "school wide" Title I program…
- **Agent 2 (`buses-and-great-brook-from-bennington.md`):** the Prismatic study's 2023 count of Pierce's morning bus run 20 at 60 minutes (district-consolidation-history fact 3 here); driving distances from Pierce School to Great Brook (2.6 miles, 6 minutes) and ConVal High (7.7 miles, 14 minutes) in good conditions (table bennington_money_drive_to_schools_2026_12_05) for P13.3.
- **Agent 4 (`conval-high-and-region-14-from-bennington.md`):** nothing new; the CTE renovation vote aimed at March 2027 and the board's January 2025 1–10 vote on the $18.7 million bond are in Peterborough's district-board-and-public-input 10. ConVal High's grade 11 results (district-school-results-compared fact 3 here) may serve P20.2.
- **Buses and Great Brook (`buses-and-great-brook-from-bennington.md`):** Pierce's August 24, 2026 newsletter links four route sheets, Bus 6 and Bus 20 (morning and afternoon) "Bennington - Rte 6/20 Pierce", at https://secure.smore.com/app/attachments/download/6a8cb4e5b88ac2bb6f99580b, .../6a8cb4f1a67ce8f98af5df38, .../6a8cb51f48dc9a087d5b4952 and .../6a8cb529b88ac2bb6f995c25; I did not read them (home stops are…
- **Money and governance (`money-and-governance.md`):** The Town of Bennington's home page posted the 2026 tax rate on 11/18/26: total $20.77 (municipal $7.57, county $1.12, local education $11.02, state education $1.06), with "Tax Rate Breakdown" and "Tax Rate Comparison" PDFs (https://townofbennington.com/wp-content/uploads/2026/11/tax-rate-breakdown-2026.pdf; raw/elementary/town/town-page-home.txt). The ConVal…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: drive.google.com (2), www.dot.nh.gov (1), broadbandmap.fcc.gov (1), www.antrimnh.org (1), www.facebook.com (1), ledgertranscript.com (1). Chrome pass, December 5, 2026 (one Sonnet agent for Bennington, Dublin and Francestown): 3 facts added and 1 rewritten. Added: ConVal's public-participation policy BEDH (it loads by script, so the research agents could not read it), NH DOE's approved Learn Everywhere list, and NH DOE's October 1, 2026 counts at ConVal High (606) and Great Brook (206). Rewritten: district-budget-and-cost 2, which had said no FY'28 budget figures were posted; ConVal's December 1 materials folder opens without a sign-in and holds the 12-page draft budget summary. Still open: ConVal's October 8, 2026 "Town Apportionment Review", ConVal's December 1 board minutes (not posted), NH DOE's 2027-28 suggested calendar (a PDF Chrome cannot read) and ConVal's special education process page (a sign-in wall).
