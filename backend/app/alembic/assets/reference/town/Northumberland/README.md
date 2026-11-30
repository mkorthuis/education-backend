# Northumberland: Research for Ask NH Education Facts

Cited facts and figures for answering Northumberland, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 5 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Northumberland's students attend Groveton Elementary School (GES, kindergarten to grade 5) and Groveton High School (grades 6–12, about 200 students) in the Northumberland School District (SAU 58, shared with Stark and Stratford), with career programs elsewhere (check where the bus goes, around 6:30 a.m.) and White Mountains Community College. Lancaster, Whitefield and Berlin are researched; Northumberland has no research of its own.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `career-and-after-graduation.md` | How Groveton High School Students Reach Career and Technical Programs; Groveton High School: Shop and Metal Classes, Early College,…; Apprenticeships, Rotobec and White Mountains Community College…; Scholarships Open to Groveton Students for Trade School or Tools; Hosting a Student at Work: ELO Host Agreements and Programs Groveton… | 5 | 30 | 3 | 7.0 MB |
| `groveton-elementary-and-families.md` | School Hours, Care, Calendar and Absences; School Buses, Routes and Storm Closings; How Schools Reach Families; School Meals, Prices and Applications; Counseling, English Learners and Student Support; Public Preschool Programs by District; Kindergarten Registration by District; Fees and Costs Families May Pay; Devices, Technology Rules and Phones | 14 | 74 | 3 | 4.3 MB |
| `groveton-high-school.md` | Questions answered wholly by earlier files; New topics proposed; Searches used | 14 | 88 | 1 | 6.6 MB |
| `groveton-support-and-choices.md` | Biggest findings; Questions answered wholly by earlier files; New topics proposed | 10 | 95 | 4 | 0.7 MB |
| `money-and-governance.md` | The budget.; The tax rate.; SAU 58 costs.; Buildings and bonds.; Meetings. | 11 | 62 | 10 | 7.2 MB |
| **Total** | | **54** | **349** | **21** | **26 MB** |

`brief.md` is the brief the research agents worked from. 5 agents (Sonnet) used about 2.77 million tokens.

## Checks

- **Parser:** all 5 files pass the backend's parser (`tools/check_mine.sh "Northumberland"`): 349 facts, 21 tables, 21 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 45 partial, 14 full, 1 with a written gap and no facts.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Northumberland 267, sau 58 58, town Northumberland 19, district Heartwood Public Charter School 3, town Berlin 2.
- **Pending facts:** 5 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 5 total 26 MB; each is under 100 MB.
- **Quotes:** 896 of 913 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | The district's 2026-27 ESEA needs assessment gives Groveton Elementary and the middle school ESSA achievement ratings of… (`groveton-support-and-choices.md` fact 8) | `raw/middle/northumberland-title-needs-assessment-2026-27.txt`: every figure in the fact found in the saved copy |
  | At its November 10, 2026 meeting the Northumberland School Board heard that splitting the district's grades as K-6 and 7… (`groveton-high-school.md` fact 4) | `raw/high/minutes-2026-11-10-draft.txt`: every figure in the fact found in the saved copy |
  | At the March 16, 2024 school district meeting a resident asked whether $50,000 more was needed in the special education… (`money-and-governance.md` fact 9) | `raw/money/town/northumberland-2024-town-report-extract.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 33 facts have every figure there; 9 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 50 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| An after-school program at GES runs past 4:30 (P1.1) | Not found. GES's calendars list a "WMSI After School Program" on Mondays in fall 2025 (White Mountain Science, Inc.), with no hours, fee or grades posted; the handbook says the playground… |
| A text goes out about a two-hour snow delay (P1.2) | Partly true. SAU 58's feed shows delay notices marked as sent by text and push at 3:41 a.m. (January 2024) and 4:18 a.m. (April 2025) by the feed's clock, and one at 6:01 p.m. the evening… |
| No public pre-K, so parents drive to Lancaster or Whitefield (P3.1) | Public pre-K: none found. SAU 58 links a free online at-home program (Waterford Upstart), and NH DOE's October 2026 count shows no Northumberland preschool. A Head Start center (Tri-County… |
| The Alma portal and a "new grading system" (P9.1) | Alma is real: GES uses it for progress reports, attendance and forms, and the office helps with accounts. "New" is not supported: GES calls itself competency-based, and the board's grading… |
| Free breakfast and lunch come automatically (P9.2) | Only for some: a household on SNAP, TANF or FDPIR, or a foster, homeless, migrant or runaway child, or a child in Head Start, is eligible without an income form; everyone else applies. A… |
| GES has a counselor (P9.3) | True: the staff directory lists an "Elementary School Counselor" (and an "Elementary SAP"), the counselor's schedule is Monday to Friday 7:30 to 3:00, and the counselor teaches monthly… |
| Kindergarten registration opens at a known time (P10.1) | No opening date or form was found. Policy says register "before opening day and as early as possible" with proof of a physical, immunizations, a birth certificate and proof of residency;… |
| The morning bus time on "our road" and the ride for a little child (P10.3) | The 2025-26 sheet lists two Groveton buses by street (full morning runs of 65 and 35 minutes; a child picked up later rides less); no 2026-27 sheet was found and new riders are told to… |
| A Chromebook or hotspot can go home (P13.1) | Not found. The handbook says the district provides devices for classroom use and says nothing about take-home devices or hotspots; the tech page only takes email tickets… |
| A move inside town changes the bus stop or paperwork (P13.2) | Partly: the bus stop changes only by a written request to the transportation coordinator (approvable for a year, half year or quarter), a note and bus pass cover other pickups, and the… |
| Field trips and sports fees are covered when a family cannot pay (P13.3) | Not found either way. No trip or sports fee amount or waiver rule is posted; policy says trip financing is arranged before the trip and athletes must carry accident insurance the district… |
| The school runs weekend food bags or coat drives (P14.2) | Not found. No such program appears in the handbook, letters, newsletters, news feed or policies; End 68 Hours of Hunger lists no Coos County program; the NH Food Bank lists no pantry in… |
| Churches and volunteers can partner with the schools (P14.3) | Supported: policy KA says faith-based organizations' support "will be sought," and policies set the steps (volunteer application, background check, gift rules, facility use permits, no… |
| The bus can drop the children at the dad's house one week and the mother's (in Stark) the next (P18.1) | Not supported as stated: the policy says the district need not carry a child beyond its district limits, and Stark is a separate district; parents with separate households are told to ask… |
| Both parents get report cards, discipline calls and snow-day alerts (P18.2) | Partly: policy JHC treats each parent as having equal authority, including to inspect records, unless a court order says otherwise. No source says how Alma accounts or the call alerts are… |
| "GHS only has about 200 kids across grades 6 through 12" (P11.1) | **Confirmed.** The School Profile page says "Enrollment: 190–200 students (6-12)" (district-classrooms-and-staff 1). The site's data shows 79 students in grades 6–8 and 121 in grades 9–12… |
| A student could "run out of math classes" by junior year (P11.1) | **Not by junior year on the posted sequence, but after senior year.** The 2026-27 Program of Studies lists math through Calculus (grade 12, Early College), and its pathway chart has a… |
| "Everything advanced [is] stuck on a computer screen through VLACS" (P11.2) | **No: the catalog lists AP courses taught in the building, but the College Board's ledger does not yet show them authorized.** The Program of Studies lists six AP courses taught by high… |
| 6th and 12th graders are in "the exact same building" (P12.1) | **Confirmed.** Grades 6–12 are in one building at 65 State Street under one K-12 principal and a GMS/GHS assistant principal (district-classrooms-and-staff 1–2). |
| 6th graders get "their own wing and lunch period" (P15.1) | **Lunch: yes. Wing: no source says.** The bell schedule gives middle school its own lunch in period 5 (11:24–12:12) while high school lunches run 12:15–1:22… |
| The move is from a "tiny K–5 building to a 6–12 school" (P15.1) | **Confirmed.** Groveton Elementary is K–5; GHS is 6–12. In November 2026 the board heard that restructuring as K-6 and 7-12 is one option being looked at for the budget… |
| The district may or may not have "fixed" the phone and AI rules (P16.3) | **Both are now written policies.** Phones: policy JICJ (adopted August 13, 2025) bans personal devices from the first bell to dismissal, lunch included (district-technology-and-phones 1).… |
| A "late bus" after basketball practice (P18.3) | **No late bus is posted.** The posted SAU 58 bus schedule is the 2024-25 sheet and lists no run after about 2:40 p.m.; the handbook tells bus students to make other arrangements after… |
| The school has a policy on "preferred names or pronouns" (P19.1) | **None found.** The handbook, Program of Studies and the file names in the board's Section A and J policies contain no policy on names or pronouns. The harassment policy names gender… |
| A counselor available to a teen of any grade (P19.3) | **Staffing is narrower than the question assumes.** GHS's Guidance page lists a school counselor for grades 10–12 and a student assistance (SAP) counselor for grades 6–12… |
| A student could be "labeled truant" or lose credit fast (P20.1) | **Two separate rules.** Credit: more than 16 absences from a full-year course (8 from a semester course) gives an "AF" (administrative F). Truancy: 10 unexcused half-days… |
| He can make up failed classes "over the summer in Groveton" (P20.2) | **Only an online route is described.** The Program of Studies names the Edgenuity online program for credit recovery "(during Summer School)" and retaking the course; no summer session's… |
| Groveton High has "around 190 to 200 kids" (P5.1) | **Right.** The school's profile says "190-200 students (6-12)"; the principal's November 2026 report counts 192 in grades 6 to 12 and 105 in kindergarten to grade 5 (297 in all)… |
| Kids may be "sharing one case manager" (P5.1) | **Can't be confirmed.** A "Special Education Case Manager" job description exists (approved June 9, 2026), and the middle and high school special educator position is described as open in… |
| Speech or OT "full-time" or "once a week" in the building (P5.3) | **Not published.** The reports list a speech language assistant (district employee) and an occupational therapy assistant (employed by "NCES") and name no licensed speech-language… |
| "A state voucher" (P3.3) | **The program is the Education Freedom Account (EFA).** It is funded from state education money and is not limited by income since June 10, 2025 (library efa-eligibility-and-cap 1). The… |
| Sending a child "somewhere else" (P3.3) | **The board's open enrollment policy approves no outgoing requests "at this time,"** except where the law requires it or in extraordinary circumstances… |
| An ELO as the way to take "just one or two classes at GHS" (P7.2) | **Not quite.** An ELO is credit for learning outside the classroom, for study "not currently available at GHS" (district-enrichment-and-advanced-learners 1-4). Taking one or two existing… |
| Paperwork "at the start and end of the year" (P7.3) | **Out of date.** SAU 58's policy IHBG (last revised November 1, 2022) says "No Annual Notice Required" but describes an annual evaluation; since July 1, 2026 state law requires no… |
| Testing a 4-year-old with a speech delay (P10.2) | **Possible through the district.** SAU 58 looks for children from age 2.5, any person may refer, and the district must hold a meeting within 15 business days; a delay in communication can… |
| "STAR360 scores" for Groveton kids (P15.2) | **Exist, and the district has reported them.** As of October 1, 2026 SAU 58 gave results for GES (reading, early literacy and math) and the middle school (math); Groveton High's were not… |
| GES "114 students in 2024-25" (Brief (site data)) | **Lower now.** The principal's reports count 112 on May 29, 2026 and 105 on November 4, 2026 (comparing-small-schools 3). |

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: drive.google.com (3), sites.google.com (3), 5il.co (3), go.boarddocs.com (3), www.sau58.org (3), northumberlandnh.gov (2), scholars.unh.edu (1), unh.academicworks.com (1), aptg.co (1), www.askpetra.org (1), education.nh.gov (1), www.niche.com (1), www.schooldigger.com (1). **Done November 29, 2026, in Chrome.** Read: AskPETRA (groveton-high-school district-student-support 8), Niche and SchoolDigger for Groveton Elementary (groveton-support-and-choices school-rating-sites 3: Niche C+, SchoolDigger 137th of 230), BoardDocs (policy BEDH, money-and-governance district-board-and-public-input 8; BoardDocs' meetings list stops at March 26, 2026 and its policies match the Drive copies), the SAU 58 staff directory (only 3 people at Groveton High) and NH DOE's LEA Determinations page (no district list). The town's General Assistance ordinance, a scanned PDF the town's site gave to a plain download, was read by OCR (groveton-elementary-and-families town-family-help 6-7). Not read: the Google Drive and Google Sites pages (sign-ins), the PDF on scholars.unh.edu, the UNH scholarship page (the address now shows a vendor's marketing page), the 5il.co and aptg.co file links, NH DOE's list of community eligibility schools and the guideline amounts in the General Assistance ordinance.
