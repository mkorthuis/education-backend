# Hampton Falls: Research for Ask NH Education Facts

Cited facts and figures for answering Hampton Falls, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Hampton Falls's students attend Lincoln Akerman School (LAS, kindergarten to grade 8 with a half-day preschool; about 190 students) in the Hampton Falls School District (SAU 21), then Winnacunnet High School in Hampton (grades 9–12) in the Winnacunnet Cooperative School District, with the Seacoast School of Technology in Exeter for career programs.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `lincoln-akerman-and-families.md` | The Tiger Cub Preschool at Lincoln Akerman School; Child Care Near Hampton Falls; The LAS School Day, Early Release and Weather Days; LAS Buses and Bus Stops; LAS Meal Prices, Help and Payment; Field Trip and Sports Costs at LAS; Help With Costs for Hampton Falls Families; Recreation, Library and Camps Near Hampton Falls; Grades, Notices and Help With the Parent Portal | 13 | 52 | 3 | 2.5 MB |
| `lincoln-akerman-support-and-choices.md` | Special Education Staff, the Move to Winnacunnet and Who to Ask at…; Counselors, Responsive Groups and Help With High School Planning at…; Middle and High School Programs a District's Students Attend; Curriculum, Reading Instruction and Local Tests; Enrichment and Advanced Learners; Comparing a District's Schools: Scores, Growth and Student Needs; Private, Charter and Other School Options Nearby; School Buses, Routes and Storm Closings; Homeschooled and EFA Students' Access to District Programs | 12 | 62 | 3 | 16 MB |
| `money-and-governance.md` | The 2026-27 budget went down.; The cost per student.; Where a tax dollar goes.; The Winnacunnet bill.; SAU 21.; Sharing a middle school.; Teachers. | 9 | 58 | 11 | 17 MB |
| `winnacunnet-and-sst-from-hampton-falls.md` | Winnacunnet Buses in Hampton Falls; From Lincoln Akerman School to Winnacunnet; Winnacunnet's Marine Corps JROTC Costs; The NHIAA Rule on Club Teams and School Teams; Winnacunnet Teams and Physical Education Credit; Winnacunnet's Art, Music and Theater Courses; Life Skills Courses at Winnacunnet; Scholarships, Careers and Paths After High School; What Winnacunnet Graduates Report Doing Next | 10 | 33 | 1 | 1.7 MB |
| **Total** | | **44** | **205** | **18** | **37 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.1 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Hampton Falls"`): 205 facts, 18 tables, 18 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 39 partial, 20 full, 1 with a written gap and no facts.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Hampton Falls 119, district Winnacunnet Cooperative 31, town Hampton Falls 24, sau 21 12, (no place) 5.
- **Pending facts:** 1 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 37 MB; each is under 100 MB.
- **Quotes:** 468 of 470 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | To reach a child at Lincoln Akerman School during the day, the handbook says students are called from class to the offic… (`lincoln-akerman-support-and-choices.md` fact 2) | `raw/middle/las-family-handbook-2026-27.txt`: every figure in the fact found in the saved copy |
  | At Lincoln Akerman School, the handbook says information about the special education program is available from the Direc… (`lincoln-akerman-support-and-choices.md` fact 6) | `raw/middle/las-family-handbook-2026-27.txt`: every figure in the fact found in the saved copy |
  | SAU 21's Safety Compliance and Title IX page gives families an online bullying reporting form, links the Hampton Falls p… (`lincoln-akerman-support-and-choices.md` fact 5) | `raw/middle/sau21-safety-compliance-title-ix.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 23 facts have every figure there; 21 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 51 derived facts were skipped.
- **Done in review:** this file's agent found home-stop house numbers in Seabrook's raw bus sheets; 580 stops in four files were redacted to "(house stop)".

## Premises checked

| Question says | What the sources show |
|---|---|
| A half-day preschool with a waitlist (P1.1) | **Correct.** The Tiger Cub Preschool is half-day (2 1/2-hour sessions), openings are limited, a random lottery is used if applications exceed spaces, and children not offered a spot go on… |
| Kindergarten is full-day (P1.2) | **Correct.** LAS's "at a Glance" page says "Full day kindergarten" and the handbook gives kindergarten the same 8:30 a.m. to 2:50 p.m. day as grades 1–8 (district-school-day-and-calendar… |
| A kindergartner stays with "the same 15 kids" through 8th grade (P1.3) | **Not quite.** LAS had 15 to 25 students in each grade on October 1, 2025 (185 in all, 15 in preschool). Classes that started kindergarten at LAS had 15, 23 and 23 children and ended grade… |
| School starts at 8:30 and ends at 2:50; is there before- or after-care at LAS (P2.1) | **Hours correct.** Drop-off opens at 8:10, doors lock at 8:30 and dismissal is 2:50. No LAS before- or after-school care program is described in the handbook or on its website… |
| Costs of lunches, field trips and middle school sports (P11.1) | Lunch is $3.75 (breakfast $2.50), reduced-price lunch $0.40 and reduced-price breakfast free. No field trip or sports fee amount is posted (district-meals 1; district-fees 1–2). |
| Work in Portsmouth by 8:00 a.m. (P11.2) | LAS doesn't admit walkers, bike riders or car drop-offs before 8:10 a.m. unless a teacher gives permission, and runs no before-care, so a drop-off before 8:00 isn't something the school… |
| Renting, license not yet switched (P12.3) | **A gap.** LAS's registration page asks for three kinds of proof, the first a NH driver's license showing a Hampton Falls address; its residency affidavit lists a lease, electric bill,… |
| Twins entering 1st grade; new subdivisions (P14.3) | LAS has had one first-grade teacher: 21 students on October 1, 2025 (above the state's "strive for" 20, below its maximum of 25 for kindergarten to grade 2). The Planning Board's 2026… |
| "Music is just once a week" (P16.1) | Not what the school says: its "unified arts" list band, chorus and guitar, with two concerts a year; weekly minutes and the grade band starts in aren't posted… |
| Enrolling after an October closing (P20.3) | LAS takes new-student registration through an online portal with three proofs of residency; no processing time or bus-assignment timeline is posted (district-student-support 1). |
| "Over $32,000 a year per kid" with "about 200 students" (P3.1) | Out of date. The 2026 warrant printed $35,941.27 for 2024-25; $32,620 was 2022-23 and $33,743 was 2023-24 (site data). LAS had 190 students on October 1, 2024 and 185 on October 1, 2025… |
| "$14.29 tax rate" (P3.2) | Unconfirmed. The town's Tax Rate page says "The tax rate for 2026 is $14.29", but its November-December 2026 newsletter says the 2026 rate "has not yet been set", and the state's rate… |
| Sharing a middle school "with North Hampton or Seabrook" (P3.3) | No talks with North Hampton or Seabrook were found. The boards of Hampton Falls and Hampton explored tuitioning Hampton Falls's grades 6 to 8 to Hampton Academy in 2017 and the idea came… |
| Youth employment papers "signed at the SAU #21 office in Hampton" (P10.1) | The SAU 21 office is in Hampton (2 Alumni Drive). But state law lets a school principal or a person the principal authorizes, or a parent or legal guardian, issue the certificate, so a… |
| "Budget keeps going up every March" with no more kids than ten years ago (P10.2) | Mostly right: the budget rose in 5 of the 6 yearly votes from 2020-21 to 2025-26 (it fell 1.3% for 2021-22), but not for 2026: the 2026-27 budget is 0.79% lower. LAS had 244 students in… |
| "Just one town vote in March" (P14.1) | The LAS budget is one ballot vote in March after a deliberative session in February. Hampton Falls voters also vote on Winnacunnet's budget with three other towns, and SAU 21's budget is… |
| LAS "one of the best small schools on the Seacoast" and "Winnacunnet's math scores" (P14.2) | No outside ranking was read. LAS beat the state in 2023 to 2026. Winnacunnet is tested in grade 11 only, and its grade 11 math (44% in 2026) was above the state's grade 11 (30%); the… |
| "Based on how many kids we send, or on property values?" (P18.1) | Both, half and half for operating costs; building costs by value alone. |
| The SAU 21 budget "goes up for cost-of-living raises" every year (P18.2) | The SAU's expenditures rose every year from 2022-23 to 2026-27 (19.5% in all, **derived**), but the sources don't itemize its raises. The 3.2% cost-of-living raise in the 2026-27 district… |
| "A 50-page budget PDF" (P18.3) | The district posts a 29-slide presentation with a plain paragraph for each budget area, a 3-page line-item budget summary and a year-to-date expense report; the full annual report is 62… |
| A child is "guaranteed" LAS and then Winnacunnet (P20.1) | Hampton Falls is a member of the Winnacunnet Cooperative and runs LAS for preschool to grade 8; no boundary exception was found. LAS registration is by proof of address. |
| Teachers "stick around" or "a lot of churn" (P20.2) | The lists show little churn: 0 to 3 of about 31 teachers and specialists missing from one list to the next. Reasons for leaving aren't given. |
| A "20-person 8th grade class" and "a 1,000-kid high school" (P6.1) | **About right, and the class varies.** The site's data show LAS's eighth grade at 11 students in 2021-22, 32 in 2022-23, 18 in 2023-24 and 27 in 2024-25, and 21 Hampton Falls residents in… |
| A 7:45 start (P6.2) | **Confirmed.** WHS's bell schedule starts block 1 at 7:45 a.m. (warning bell 7:40) and dismisses at 2:30 p.m. (district-transportation 4). |
| A "separate bus" (P6.2) | **Yes.** WHS posts its own nine-route sheet, and three routes (WHS-6, WHS-8, WHS-10) run on Hampton Falls streets, with the first pickup at 6:50 a.m. and arrival at 7:25 a.m.… |
| Building trades or welding at SST in Exeter (P6.3, P7.1) | **Confirmed.** WHS's guide lists SST's Building Construction Technologies, Welding Technologies and (new in 2026-27) Electrical Technologies; WHS students ride the SST bus from WHS (shared… |
| "90 minutes a day" at SST (P7.2) | **Confirmed.** WHS's guide says SST classes "meet every day for an hour and a half"; first-year WHS students attend 9:30–11:00 a.m. and second-year students 12:20–1:50 p.m., both before… |
| "A real trade license" through the school (P7.3) | **Not from a school program alone.** SST lists industry certifications (OSHA 10, welding, LNA license) but state licenses for electricians and plumbers need an apprentice license,… |
| A Marine Corps JROTC program (P12.1) | **Confirmed.** WHS offers Marine Corps Junior ROTC, taught by retired Marines, with Leadership Education 1 through 8; its budget lists ROTC salaries and a federal reimbursement… |
| A "trimester schedule" (P12.2) | **Confirmed.** WHS runs three trimesters, six classes each (five for seniors); most courses give 2 credits a trimester (school-programs-after-grade-6 8–9). |
| PE credit for club sports (P15.3) | **None found.** The guide and handbook list no PE credit or excuse for club or school sports; Leadership Education 1, 3 and 6 are the only substitutes (district-pe-outdoor-and-athletics 2). |
| "Running Start" (P19.1) | **Renamed.** The Community College System now calls it "Early College At Your High School"; WHS's guide still uses "Running Start" for three Great Bay courses, and its SNHU courses are… |
| An evening program (P19.2) | **Confirmed.** WHS's Evening Program (adult diploma, HiSET preparation and credit recovery) meets Tuesday to Thursday evenings 5:30 to 8:30 (shared file:… |

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.sau21.nh.gov (6), go.boarddocs.com (2), simbli.eboardsolutions.com (2), www.winnacunnet.org (2), www.mcjrotc.marines.mil (2), docs.google.com (1), www.revenue.nh.gov (1), www.dol.nh.gov (1). **Browser pass, November 29, 2026 (Chrome):** 14 facts added. SAU 21's BoardDocs opens in a browser (it refused the agents): the Hampton Falls policies EEA and EEAB (district-transportation 5-6), EFAA (district-meals 7), JH (district-school-day-and-calendar 5), JFAA (district-student-support 6), IIB and JG (district-classrooms-and-staff 5-6), JJJ (district-homeschool-access 5-6) and JICJ (district-technology-and-phones 8), and Winnacunnet's EEA and EEAB (district-transportation 5), IK and IHBG (graduation-requirements 3-4); winnacunnet.org's Service Organizations page (school-programs-after-grade-6 12). Premises: JFAA doesn't list what proves residency (P12.3 stays a gap); JJJ gives homeschooled, charter and private school residents the same access as enrolled students (P8.1); Winnacunnet's credit policy lets the principal grant credit for similar courses from approved schools and gives no rule for out-of-state schools beyond Vermont and Maine. Not read: the SAU 21 and WHS 2026-27 calendar PDFs, DRA's 2026 tax rate sheet and the MCJROTC cadet handbook (PDFs; Chrome's viewer can't be read), the Hampton Falls board minutes in BoardDocs, the LAS technology plan (Google sign-in). The DOL youth employment page has moved and says nothing on certificates; winnacunnet.org's counseling address is a 404 page.
