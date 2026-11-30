# Madbury: Research for Ask NH Education Facts

Cited facts and figures for answering Madbury, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Madbury's students attend Moharimet School in town (kindergarten to grade 4), Oyster River Middle School (grades 5–8) and Oyster River High School (grades 9–12) in Durham, all in the Oyster River Cooperative School District (SAU 5, with Durham and Lee), with career programs in Dover, Somersworth or Rochester.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `moharimet-and-families.md` | Moharimet's Buses in Madbury, Ride Times, Drivers and Rules; Moharimet's Day, Instructional Time and Care When School Is Closed; What the Seven Rivers After-School Day at Moharimet Looks Like; Waitlists and Costs for Child Care and Before-School Care Near Madbury; Oyster River's Preschool From Madbury; Moharimet's Classrooms, Staffing and Substitutes; Reading Help at Moharimet and Title I; Hands-On and Outdoor Learning at Moharimet; Devices and Screens at Moharimet | 14 | 50 | 2 | 8.8 MB |
| `moharimet-support-and-oyster-river-middle.md` | Scores and reputation (P2.1, P9.1); The jump to the middle school (P2.2); Support (P7.1-P7.3, P17.1); Getting to Durham and after school (P12.1, P12.2, P20.1, P20.2); Diversity (P5.3); Homeschool (P11.1-P11.3) | 12 | 48 | 5 | 6.3 MB |
| `money-and-governance.md` | School Taxes and State Aid; School Budget, Costs and Pay; School Buildings, Repairs and Capital Funds; Sharing an SAU: Seats, Votes and Costs; School Board Meetings and Public Input; Town Government and Civic Spaces; Who May Vote in Local Elections, Absentee Voting and Who Turns Out | 7 | 58 | 6 | 13 MB |
| `oyster-river-high-and-career-from-madbury.md` | 12 fact topics, 58 facts and 3 number tables.; Tables; Main findings | 12 | 58 | 3 | 7.7 MB |
| **Total** | | **45** | **214** | **16** | **36 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.03 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Madbury"`): 214 facts, 16 tables, 16 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 27 full, 33 partial.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Oyster River Coop 186, town Madbury 13, (no place) 4, town Durham 3, sau 5 1.
- **Pending facts:** 27 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 36 MB; each is under 100 MB.
- **Quotes:** 433 of 444 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | GreatSchools' page for Oyster River Middle School, read November 29, 2026, shows an overall rating of 8 out of 10 ("New… (`moharimet-support-and-oyster-river-middle.md` fact 3) | `raw/middle/ratings/greatschools-orms-2026-11-29.txt`: every figure in the fact found in the saved copy |
  | UNH's Community Literacy Center in Murkland Hall, Durham, offers one-on-one literacy tutoring for students in grades K–1… (`oyster-river-high-and-career-from-madbury.md` fact 1) | `raw/high/unh-community-literacy-center-tutoring.txt`: every figure in the fact found in the saved copy |
  | Oyster River Middle School's handbook says a field trip's information letter to parents explains "the intent and cost of… (`moharimet-and-families.md` fact 3) | `raw/elementary/orms/orms-handbook-2026-27-excerpt.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 31 facts have every figure there; 6 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 52 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| A Moharimet bus picks up "on our end of Lee Road" (P1.1) | Yes. The district's lookup lists two morning stops on Lee Road on route MO 19, at 8:37 and 8:48 a.m. (the last stop before the 9:00 start), and drop-offs at 3:36, 3:37 and 3:48 p.m. Which… |
| There is an after-school program "right at the school" (P1.1) | Yes. Durham Parks and Recreation's Seven Rivers program runs in Moharimet's cafeteria, gym, playground and woods until 5:30 p.m. ($35 a day), and Growing Places' "Our Time" runs before… |
| Kindergarten classes may be too big for one-on-one help (P1.2) | About 18–19 children a class in August 2026, each room with a certified teacher and a paraprofessional. The School Board planned four kindergarten classes for Moharimet's 72 kindergartners… |
| Oyster River's preschool has spots for "typical peers" (P1.3) | Not clearly. The program's "primary purpose" is special education for ages 3–5; "some children from the community are also enrolled." It is at the high school in Durham (2.9 miles, about 8… |
| Daycare and before-school care have waitlists you must join early (P9.2) | Partly. Growing Places says openings come mainly in late June and early September from a waiting list; UNH's child care center runs a lottery with a March 1 deadline and a waitlist; the… |
| Parents learn of snow days and two-hour delays by some notice (P12.3) | Yes. ParentSquare messages and local radio and TV, with decisions by 5:30 a.m.; two-hour delays start Moharimet at 10:50; five snow days are built into the calendar. The "Our Time" program… |
| First graders may be "stuck on Chromebooks all day" (P14.1) | No source says so or shows otherwise. The district says it limits screen time in grades K-6 and keeps laptops at school; Moharimet lists a "Year of Farming," a sugar house and wood trail… |
| A child who can't sit still may be sent to the office (P14.2) | The handbook describes restorative practices, guideline-only discipline and the school counselor, Open Circle and MOH TIME lessons; it gives no steps for a restless young child and no… |
| School lunch costs and food quality (P14.3) | Lunch is $3.25 in grades preschool to 4 and reduced-price lunch is free (Durham file). The December menu lists pizza, lasagna, tacos, wraps and a "Garden Bar," with daily alternatives. No… |
| Oyster River teacher pay and retention compare with Dover, Portsmouth and Exeter (P15.1) | Pay comes from the site's data (2025-26). The 2026-27 schedule runs from $56,103 to $94,951 under a contract with raises of about 3.5%, 3.5% and 4%. No turnover or retention figure was… |
| Paraeducator and bus driver shortages are "still causing headaches at Moharimet and the middle school" (P15.2) | Bus drivers: yes. The 2026 annual report says routes longer than 40 minutes were caused by driver shortage (27 of 31 drivers in fall 2025), and a bus driver posting with a $2,500 sign-on… |
| Newsletters and portal messages may be hard to translate (P17.2) | ParentSquare translates posts into a chosen language and the website has a Translate button (Durham file); registration forms are in English; no source measures what families miss. |
| Families can sign up for free or reduced-price meals privately (P17.3) | Yes. The application is online in LINQ Connect and processed in the district by the Child Nutrition Director only. Reduced-price meals are free. An approved application also waives the $20… |
| Middle school sports, instruments and field trips may have large fees (P20.3) | No participation fee is posted for middle school sports, which the district budgets under NHIAA fees; Outing Club trips cost $22 to $55; field trip letters state the cost; instrument… |
| "We just voted down the tax cap in November" (P3.1, P10.1) | Correct for the district. Question 2 got 3,884 yes and 4,803 no across Durham, Lee and Madbury (about 45%), short of the 60% needed. Madbury's own voters were 54% yes (570 to 480 in the… |
| The new budget will "bump my property tax bill next year" (P3.1) | Not yet known. The board had not set the FY28 budget (due December 2, 2026), and the FY28 tax rate is set in fall 2027. In the one comparable case, the district's FY27 estimate for Madbury… |
| "The district's share keeps going up" (P3.2) | Not for Madbury's share of the three towns' school taxes: 15.5% in 2018 and 14.3% in 2025 (derived). Madbury's own school tax dollars did rise 27.6% from 2018 to 2025 while its resident… |
| "Paying a ton for building upkeep and roofs" (P3.3) | Partly. Moharimet's roofs are mostly in good condition (rubber roof restored in 2020; the original 1989 metal roof leaks and needs sealing), its boilers date from 2018, and the 2024… |
| An interim superintendent, and "finalists" (P5.1, P15.3) | The interim is Suzanne Filippone. There are no finalists: the search began with internal candidates only and she is the one candidate; interviews ended November 18 and the board was… |
| The cost is split among Madbury, Lee and Durham (P6.1) | Correct. The district splits the amount raised by taxes using each town's equalized property value and its share of enrollment; the FY27 estimate was Durham 52.1%, Lee 33.0%, Madbury… |
| New "vans and buses" in the budget every few years (P6.2) | Buses, yes: the district buys through 5-year lease-to-own agreements and starts a new lease as each one ends. Two buses were ordered in September 2026 (one replaces an older bus; one… |
| The state "isn't sending enough" funding (P6.3) | The FY27 general fund revenue budget has 16.4% from state adequacy aid and the statewide education tax and 75.3% from local taxes (derived). For FY28 the district expected to lose about… |
| A "big school bond" could follow a purchase (P9.3) | The only bond in 2026, $9,827,000 for both elementary schools, failed at 49.3% yes (3/5 needed). The district estimated it would have added $0.07 per $1,000 in year 1 and $0.37 in year 2… |
| "A 4-5% FY28 budget" (P10.1) | The 4.5%-5% was the finance committee's planning target (November 12), not a vote or limit. The first draft was about 8.6%; on November 19 the administration's cuts brought it to about… |
| Health insurance and contracts drive increases (P10.2) | Partly. In the first FY28 draft, salaries, wages and benefits make up about 40% of the $5.26 million increase and building and capital items about 45% (derived); health insurance is… |
| Meetings can be watched on YouTube (P10.3) | Correct: live on the district's YouTube channel and ORTV Channel 95, with archives. Speaking is only at public comment at a meeting; the policy text read has no remote option, and the… |
| Madbury's taxes are lower than Durham's, "same schools" (P16.2) | In 2025 only in the total ($17.94 against $18.87). Madbury's school rate was higher ($12.76 against $11.85); its lower total comes from municipal and county rates. At full value, rates… |
| A renter can vote on the school budget (P19.1) | Yes, if registered in Madbury as the one place the person lives for voting; owning is not required, and renting for more than 30 days and student status are accepted evidence (RSA 654:12,… |
| He can take hands-on shop or career-tech classes "through Oyster River" (P4.1) | **Correct.** ORHS has six half-credit Technology Education electives (Lee file, school-programs-after-grade-6 7), and CTE at Dover (Electrical Technology, Welding, Building Construction),… |
| He has to bus over to Dover or Somersworth (P4.2) | **Correct, and Rochester too.** The district buses CTE students (12 shuttles a day) and the Program of Studies says "Transportation to the CTE Centers is provided." A student may not drive… |
| Paid apprenticeships or local business internships for school credit (P4.3) | **Partly.** ORHS internships earn pass/fail credit, but its Program of Studies describes them as "unpaid" in one place and "paid/unpaid" in another (school-programs-after-grade-6 7).… |
| Middle and high schoolers can take real college classes at UNH for free or cheap (P5.2) | **High school only.** Juniors and seniors may take one UNH course a year free and a second at $300 a credit (Durham file); UNH's catalog opens CATS to juniors and seniors. No UNH course… |
| Weird family schedules are handled by "absences or makeup work" rules (P8.1) | **Rules exist and differ by grade.** See district-school-day-and-calendar 1–9. |
| The high school has "AP and honors classes" (P8.2) | **Partly.** ORHS has 14 AP courses and Early College courses; its Program of Studies uses "Honors" only for the honor roll (district-enrichment-and-advanced-learners 1). Whether grading is… |
| "Kids actually paying attention in class" (P8.3) | **Not measurable from sources.** The district reported a May 2025 survey (93% agreed limiting phones in class is important) and administrators' observations (district-technology-and-phones… |
| Counselors "overloaded" (P13.1) | **About 200 students per counselor** (Durham file, derived), under the state maximum of 300. |
| A freshman can do an ELO (P13.3) | **Partly.** Independent Coursework and Career Exploration carry no recommended grade; Internship, Advanced Study and Peer Instructor are recommended for grades 11–12… |
| ORHS is choosing between the SAT and competency-based grading (P18.1) | **Both exist, in different places.** The SAT is the state's grade 11 test; ORHS transcripts show letter grades; the competency scale is the middle school's (Durham file,… |
| He can retake a big test or do extra work (P18.2) | **No written rule found.** The handbook's only written reassessment rule is for academic-integrity cases (district-curriculum-and-assessment 2). |
| The district partners with UNH graduate students for tutoring, student teaching or sustainability (P19.3) | **Some, informally.** UNH nutrition graduate students run an annual food waste study at ORMS (Durham file); UNH's own listing of student-teaching schools named Moharimet and ORMS and ORHS… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Durham `elementary-and-early-years.md`:** district-transportation fact 3 (from the handbook) says a driver brings a K-2 child who has no adult at the stop back to the school; the August 27, 2026 bus notice says the district will call the parent and give the location of the route's last stop (district-transportation fact 6 here). Its district-classrooms-and-staff fact 4 and the table…
- **Lee `mast-way-and-families.md`:** its "Not retrieved" item for the 2026-27 bus route notice is answered by https://www.orcsd.org/moh/news/1830094/2026-2027-bus-routes-now-available (August 27, 2026; raw/elementary/news/news-bus-routes.txt). Lee `middle-and-high-school.md` (its "For another file" note on the annual report) gives "27 Bus Drivers" as the current count; the report's own date line ("Current fuel costs…
- **Durham `support-and-choices.md`:** district-classrooms-and-staff fact 4 (the November 21 job board, with a paraeducator posting closing November 27) is updated by district-classrooms-and-staff fact 4 here: on November 29 the board listed no paraeducator category.

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.madbury.gov (2), scholars.unh.edu (2), www.youtube.com (2), www.littletreeeducation.com (1), www.madbury-nh.gov (1), www.facebook.com (1), www.education.nh.gov (1), www.niche.com (1), my.doe.nh.gov (1), www.townofmadbury.com (1), www.revenue.nh.gov (1), www.sos.nh.gov (1), www.unh.edu (1), manchester.unh.edu (1). **Browser pass, November 29, 2026 (Chrome):** 7 facts added. madbury.gov opens in a browser (it refused the agents): voter information and registration, clerk hours and the Select Board's role as assessors (money-and-governance voting-in-local-elections 4, town-government-and-civic-spaces 3-4); the Secretary of State's registration page, including the October 22, 2026 ban on student ID cards as proof of identity (voting-in-local-elections 5); NH DOE's special education complaint process and its decisions dashboard, which lists no Oyster River entry (moharimet-support-and-oyster-river-middle district-special-education-services 10-11); Niche's district grades (school-rating-sites 5). Not read: the town's 2026 warrant, budget, 2025 annual report and tax rate pie chart (PDFs; Chrome's viewer can't be read and the town's host blocks curl), DRA's 2026 rate sheet, NH DOE's cooperative apportionment formulas (PDF), UNH's CATS page ("Access denied" in Chrome too) and the UNH repository copy of the annual report. The town posts no page on the 2025 revaluation, tax rate or exemption amounts.
