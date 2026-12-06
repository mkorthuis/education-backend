# Lisbon: Research for Ask NH Education Facts

Cited facts and figures for answering Lisbon, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Lisbon's students attend the Lisbon Regional School District, which became its own school administrative unit, SAU 110, on July 1, 2026, after leaving SAU 35. It runs Lisbon Regional School at 24 Highland Avenue in Lisbon: a pre-K and elementary school (to grade 5), a middle school (grades 6–8) and a high school (grades 9–12), with tuition students from Landaff and Bath and, in the site's data, the town of Lyman as a member. Career programs are at the Hugh J. Gallen Career and Technical Center at Littleton High School, with the North Country Workplace Education Program for internships.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `lisbon-day-buses-and-building.md` | Lisbon Regional's School Day, Calendar and Absences; Lisbon Regional's Buses, Storm Closings and Delays; School Bus and Transportation Rules; PowerSchool, Grade Checks, Alerts and Who to Call at Lisbon Regional; Lisbon Regional's Bullying Policy and Discipline Rules; Visitors, Drills and Safety Equipment at Lisbon Regional; How Lisbon Regional's Three Schools Share One Building; Lisbon Regional's Building, Roof, Heating and Repairs; Counselors, Mental Health Help and Enrolling a New Student at Lisbon… | 16 | 66 | 3 | 3.5 MB |
| `lisbon-elementary-and-families.md` | Lisbon Regional's Pre-K Class; Lisbon Regional's Elementary Staff; Reading and Math Help, Testing and Report Cards in Lisbon's…; Special Education Staff and Referral at Lisbon Regional; Enrollment Papers, the Nurse and Releasing a Child at Lisbon Regional; Meeting a Teacher at Lisbon Regional; Free and Reduced-Price Meal Forms and Charges at Lisbon Regional; Morning Start and Grading Dates at Lisbon Regional; The Bus to the Boys & Girls Club | 15 | 58 | 2 | 4.5 MB |
| `lisbon-high-career-and-activities.md` | Lisbon Regional High School: AP, College Credit, Online Courses,…; Lisbon Students at the Gallen Career and Technical Center in…; Internships With Local Businesses: NCWEP and Lisbon Regional; Art, Music, Drama, Robotics and Spanish at Lisbon Regional High School; Lisbon Regional Sports Teams, the PAWS Club and Outdoor Programs; School Laptops for Grades 9 to 12 at Lisbon Regional High School; Competency Grades, Weighted GPA and Transcripts at Lisbon Regional…; College Planning and Transcripts at Lisbon Regional… | 12 | 57 | 5 | 3.1 MB |
| `money-and-governance.md` | Leaving SAU 35; Taxes; Lyman, Landaff and Bath; Open enrollment and EFAs; Scores and pay; Meetings | 10 | 57 | 6 | 0.3 MB |
| **Total** | | **53** | **238** | **16** | **11 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 1.98 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Lisbon"`): 238 facts, 16 tables, 16 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 46 partial, 12 full, 2 with a written gap and no facts.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Lisbon Regional 214, town Lisbon 14, (no place) 4, sau 110 4, district Landaff 1, sau 35 1.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 11 MB; each is under 100 MB.
- **Quotes:** 637 of 644 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Until June 30, 2026 the Lisbon Regional School District (the towns of Lisbon and Lyman) was one of five districts in SAU… (`money-and-governance.md` fact 1) | `raw/money/planning/lisbon-planning-committee-report-2024.txt`: every figure in the fact found in the saved copy |
  | The Lisbon Regional School Education Foundation, a 501(c)(3) formed in 2000, says it funds grants applied for by teacher… (`lisbon-elementary-and-families.md` fact 2) | `raw/elementary/lisbonfoundation-faq.txt`: every figure in the fact found in the saved copy |
  | The Planning Committee estimated that running SAU 110 would cost $368,446 in its first year (including $52,790 of one-ti… (`money-and-governance.md` fact 4) | `raw/money/planning/lisbon-planning-committee-presentation-2025-02-12.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 35 facts have every figure there; 5 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 44 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| Kindergartners and seniors are "all in one building on Highland Ave" (P6.1) | True. The school's profile flyer says "Lisbon houses three schools (elementary, middle and high school) within one building." The pages read describe no wings or floor plan; they show… |
| Middle school hallways "get pretty rowdy" (P6.2) | Can't be confirmed or refuted from documents. The policies: teasing and horseplay are handled by teachers (Level 1), a "pattern of teasing or exclusion" by the assistant principal (Level… |
| Snow days and early releases: how early the call is made (P6.3, P15.2) | Closings and two-hour delays are announced "the afternoon or evening before, yet no later than 5:30 a.m."; early dismissal is "extremely rare" and "normally announced the previous… |
| Both parents can have separate PowerSchool logins and text alerts (P11.1) | Partly. PowerSchool's own page lets each parent create an account with their own email, username and password, using a student's Access ID and Access Password; nothing posted says how many… |
| Someone watches grades during the semester (P11.2) | Partly. The handbook says progress is "monitored weekly" with grade checks "on the first day of each school week" under an "N list" that applies to students who wish to join… |
| The bus takes "over an hour" for under six miles (P15.1) | Can't be checked: no route sheet, stop time or ride-time limit is posted. State law sets no maximum ride time (school-transportation-rules 1); the district buses children who live two… |
| A "huge roof or heating bond" may be coming (P15.3) | The minutes show a long roof problem (the "1959 part of the roof is leaking," February 2024), a new boiler (January 2024), an ESSER-funded HVAC project finished in 2024, the gym roof… |
| Kids can make up work online after a family trip (P16.3) | Partly. Vacation absences with prior notice are excused up to five days a year, and the handbook says work "must be collected prior to the student leaving"; Google Classroom is widely… |
| A counselor can place a mid-year foster student in classes (P18.1) | No timeline is posted. A foster-care policy (JFABE) was adopted in November 2024 (text not retrieved); the handbook says new students are "prorated for each class in attendance"; the high… |
| The school has a full-time counselor or mental health support (P18.2) | Three counselor roles are listed for 2026-27 (elementary, high school, and a middle school counselor who is also the special education coordinator and school psychologist). No school-based… |
| Free lunch and sports gear waivers without explaining the situation (P18.3) | Lisbon's own posted letter (2021-22 version) says foster children are eligible for free meals. No sports fee, gear fee or waiver is posted (district-meals 1, district-fees 1–3). |
| A 5:30 a.m. wake-up and a bus on the outer roads (P20.1) | No morning pickup times are posted. Riders must be at the stop "at least five (5) minutes before"; state law lets a district require a walk of up to one mile to a stop… |
| Homework piles up and home internet is poor (P20.3) | No amount of homework is set; homework counts toward the 30% formative part of grades 6-12 and a "homework club" exists. The site's Census data give the broadband figures; the county's… |
| After leaving SAU 35, property taxes went down (P2.1) | **Not shown.** The Planning Committee estimated a first-year increase ($0.34 per $1,000 in Lisbon, $0.27 in Lyman) and a smaller one after; the board chair said in April 2026 the cost… |
| "Over $25,000 a kid" (P2.2) | **Depends on the year.** The site's FY2025 cost per pupil is $24,509 (FY2024 $26,552, FY2023 $23,559); the board's January 2026 minutes list elementary $28,397 and middle $17,581. |
| "Only about a third" meet state math standards (P2.2) | **Correct for 2025 and 2026.** 35% (2025) and 34% (2026) at or above proficient; 25% in 2024. |
| Lisbon "passes open enrollment or lets out-of-town kids in" (P2.3) | **Drafted, outcome not found.** The board voted 7-0 on January 14, 2026 to draft the article for March; the vote result was not found. Out-of-town students already attend on tuition… |
| Scores lag Littleton and Profile (P9.1) | **Profile yes, Littleton not in 2026.** Lisbon was behind Profile in all three subjects in 2024, 2025 and 2026; behind Littleton in math in 2024 and 2025, ahead of it in math (34 vs 32),… |
| Teachers lost to higher-paying towns (P9.1) | **Not supported by pay data; turnover not published.** 2025-26 average salary: Lisbon $65,534, Profile $64,740, Haverhill Cooperative $64,214, Littleton $61,271, Bath $59,930, state $71,857. |
| New state law lets EFA students take a class "for free" (P10.1) | **Law yes; Lisbon practice not found.** HB 1817 (effective August 18, 2026) guarantees EFA students access to the courses of the district where they live on terms no more restrictive than… |
| "Lyman, Landaff and Bath tuition students" (P12.2) | **Lyman is a member, not a tuition sender.** Lyman pays 20.94% of the district's costs by formula (2024-25) and holds three of nine board seats. Landaff and Bath send tuition students. |
| Choice of Littleton or Profile (P14.1) | **Only through open enrollment.** Lisbon runs pre-K to grade 12; Littleton adopted open enrollment for up to 10 outside students (K-12). Lisbon's own vote result was not found. |
| Something "broken" in SAU 35 (P17.1) | **Not framed that way.** The committee said test results are "unrelated to services provided by SAU #35"; its reasons were control, cost share, and duplicated services. |
| Closing the high school is under discussion (P17.2) | **Not found.** No minutes through January 14, 2026 or the August 12, 2026 agenda mention it. Enrollment is down about 25% from its 2019 peak (**derived**); a 2026 state law now requires a… |
| Meetings are streamed (P17.3) | **Not found.** Agendas and minutes are posted; the Planning Committee's 2024 hearing was recorded; no page says board meetings are streamed. |
| Lisbon's "voucher setup" (P19.3) | **There is none.** Education Freedom Accounts are a state program (library); Lisbon's part is the open enrollment article and its handbook's activity rule. |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Bethlehem's `money-and-governance.md` (district-sau-governance 5-6, Summary "Main gaps"):** its gap "the SAU 35 assessment in dollars for each district" is filled for 2024-25 by the table lisbon_money_sau35_apportionment_2024_25 (Bethlehem $165,924, Lafayette $192,721, Landaff $35,195, Lisbon $273,516, Profile $368,082), and the Lisbon committee's estimate of what the remaining four would pay without Lisbon…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.lisbon.k12.nh.us (3), bvs.sau23.org (2), sau35.org (1), drive.google.com (1), lisbon.powerschool.com (1), www.fdmealplanner.com (1), scholars.unh.edu (1), sites.google.com (1), www.dmv.nh.gov (1), dmv.nh.gov (1), shlieb.wixsite.com (1), www.education.nh.gov (1), notchfm.com (1), www.proptax.org (1). Chrome pass, December 5, 2026 (one Sonnet agent for Lincoln, Woodstock, Lisbon and Milan): 1 fact added: the FRAC list has no Lisbon row (an inference from absence). Still open: the State Board of Education's January and April 2025 minutes (Lisbon leaving SAU 35) and NH DOE's CEP lists, which are PDFs Chrome cannot read.
