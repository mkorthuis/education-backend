# Rumney: Research for Ask NH Education Facts

Cited facts and figures for answering Rumney, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Rumney's K-8 district runs Russell Elementary School (about 84 students, kindergarten to grade 8) in SAU 48, whose office is in Plymouth. Rumney is one of seven towns (Ashland, Campton, Holderness, Plymouth, Rumney, Thornton and Wentworth) in the Pemi-Baker Regional School District, which runs Plymouth Regional High School (PRHS, about 650 students) and its career and technical center; Ellsworth and Waterville Valley send students there too.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `money-and-governance.md` | Taxes and budget; The grant; Governance; Building; Family and community | 15 | 70 | 4 | 5.9 MB |
| `plymouth-regional-from-rumney.md` | Rumney's Morning Buses to Plymouth Regional High, and the Missing…; Welding, Automotive and Applying to PRHS's Career and Technical…; Rumney Students at Plymouth Regional High: Size, the Move Up, Tours…; The Move From Russell's Special Education Team to PRHS; Working Papers for a Rumney Teenager: Who Issues the Certificate; Rumney's Scholarships: The Trustees' Awards and the New Trade and…; PRHS's Community Scholarship Program; NH Charitable Foundation Awards for Nursing and Health Care Students | 8 | 21 | 4 | 2.0 MB |
| `rumney-russell-and-families.md` | Russell's Hours, Rumney Rangers and Changing a Pickup Plan; Russell's Buses, the Two-Bus Change and Getting Home; Why Russell Has No Preschool; Kindergarten Day Length by District; Recess, Gym and Winter at Russell; Russell's Nurse, Teachers by Grade and Enrollment; Cross-Grade Reading Groups and Benchmark Tests; Enrichment and Challenge at Russell; Russell's Meal Prices, Applications and Help | 15 | 55 | 2 | 7.6 MB |
| `rumney-russell-support-and-choices.md` | Outdoor Learning, Hikes, Clubs and Teams at Russell Elementary; Homeschooled and EFA Students at Russell Elementary: Teams, Library,…; Special Education Staff, Speech and Therapy at Russell Elementary; Reading and Math Programs and Extra Help at Russell Elementary; Russell Elementary's Math and Reading Results; Arts, Languages and Hands-On Classes at Russell Elementary; Devices, Chromebooks and Phones at Russell Elementary; The Counselor, Behavior Support and Who to Call at Russell Elementary; Snow Days, Delays… | 11 | 56 | 4 | 6.6 MB |
| **Total** | | **49** | **202** | **14** | **22 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.22 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Rumney"`): 202 facts, 14 tables, 14 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 22 full, 38 partial.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Rumney 160, town Rumney 21, district Pemi-Baker Regional 16, sau 48 4, (no place) 1.
- **Pending facts:** 6 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 22 MB; each is under 100 MB.
- **Quotes:** 531 of 550 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | SAU 48's one-page Homeless Liaison Responsibilities sheet names the SAU's assistant superintendent as the liaison for it… (`money-and-governance.md` fact 6) | `raw/browser/sau48-homeless-liaison-responsibilities-transcribed.txt`: every figure in the fact found in the saved copy |
  | In 2025 the Rumney School Board spent year-end money on small building items (gym ceiling and wall painting $13,200, par… (`money-and-governance.md` fact 5) | `raw/money/rumney-school-board-minutes-2024-25.txt`: every figure in the fact found in the saved copy |
  | The Town of Rumney owns Baker Athletic Field on Quincy Road, land the Baker family gave "for the town's use as long as i… (`money-and-governance.md` fact 1) | `raw/money/rumney-master-plan-2012-excerpts.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 30 facts have every figure there; 13 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 67 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| "Almost $2.8 million a year" for Russell with "under 90 kids" (P3.1) | Close, but no source gives that figure. The adopted 2026-27 budget is $3,651,328; the part raised from property taxes (the "district assessment") is $2,877,587, up from $2,618,407.… |
| The Pemi-Baker budget vote and Rumney's share versus Plymouth's and Campton's (P3.2) | Correct in kind: Rumney pays 7.3525% of Pemi-Baker's $17,596,749 assessment ($1,293,797), Plymouth 24.0064% and Campton 19.1421%. Rumney's estimated 2026 Pemi-Baker rate is $2.99 per… |
| A "$5.7 million renovation at Russell is done" (P3.3) | Not found. The 2012 master plan lists a 1999 project that added 5,000 square feet and renovated 7,000, with no cost. The district still pays $132,255 a year of debt service; no bond… |
| Retired people can volunteer as reading tutors or help with afterschool (P9.1) | Partly: the handbook welcomes volunteers for "classroom assistants, reading groups" and more, with a criminal record check through the SAU office; the Rangers use community volunteers and… |
| Board meetings at 5 p.m. on Wednesdays (P9.2) | Correct for 2026-27: the third Wednesday of the month, 5:00 p.m. (SAU 48 schedule, October and November 2026 agendas). Earlier meetings began at 5:30 p.m., and the school's newsletter page… |
| Health insurance and bus contracts drive the increase more than teacher pay (P15.1) | Health insurance is the largest single line increase (+$52,489, 38% of the $137,545 proposed increase, derived); instruction (+$50,213, which holds the teachers' contract cost) and special… |
| SAU 48 has discussed tuitioning Rumney's 7th and 8th graders to Plymouth or Holderness (P15.2) | No such discussion found. The board's minutes (August 2024 to June 2025, August to October 2026) and 2026 warrant don't mention it; the only study found is a Rumney-Wentworth joint… |
| A "21st Century grant" (P15.3) | Correct: the Nita M. Lowey 21st CCLC grant funds the Rumney Rangers; an undated announcement on the school's home page reports a new three-year award after a five-year grant. |
| The library does story hours and summer reading with the school (P16.3) | Story time and Summer Reading are library programs (Monday Family Story Time; Summer Reading run by the children's librarian). No program run jointly with Russell was found. |
| A weekend backpack food program (P17.1) | None found on the school's pages or in the regional food guide. Found: the volunteer-run Stone Soup food pantry at the library and the summer Got Lunch program. |
| A foster child can be enrolled quickly and the school covers field trip and sports costs (P18.1 / P18.3) | Partly: transfers may start a day after the registration packet and approval, and federal guidance asks for enrollment within about three business days; field trips are usually paid from… |
| The calendar starts before Labor Day (P20.2) | Correct for 2026-27: first day August 31, 2026; Labor Day is September 7 (the calendar marks September 4-7 as the holiday). The calendar is marked "Draft". |
| Russell's ballfields and gym open to town recreation (P20.3) | Partly: school policy "encourages local townspeople to use the school facility for organized events" with a request form and negotiated fees; the town's own athletic field is Baker… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Agent 1 (`rumney-russell-and-families.md`):** the Rumney Rangers family handbook (`raw/support/rangers-family-handbook.txt`) gives the program's hours (2:40 to 5:45 p.m. on full school days, free, "NOT a drop-in program," "Currently there is no wait list needed," snacks through a USDA after-school meals program, no homework time on Fridays) and starts it "the Tuesday following Labor Day", while the September 16,…
- **Agent 3 (`plymouth-regional-from-rumney.md`):** the 2025 annual report's principal's report says five 8th graders "joined other Russell Elementary alumni at Plymouth Regional High School" in June 2025 (`raw/support/rumney-annual-report-2025-excerpts.txt`), matching the site's 5 eighth graders in 2024-25 (Thornton's `district-classrooms-and-staff` 8); Russell's 8th grade results in 2024 to 2026 are in Thornton's…
- **Agent 4 (`money-and-governance.md`):** Russell's R.E.S.T. newsletter page says "School Board Meeting - Third Wednesday of each month at 5:30pm," the minutes page says "Every 3rd Wednesday at 5:00pm," and the September 16, 2026 minutes record "The board discussed holding all future meetings at 5:00pm, instead of 5:30pm" (P9.2; `raw/support/minutes/rumney-school-board-minutes-2026-09-16.txt`); the September 30,…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.rumneynh.org (5), sites.google.com (3), drive.google.com (3), www.revenue.nh.gov (1), www.gotlunchrumney.com (1), www.rumneylibrary.org (1), www.nh.gov (1), docs.google.com (1), forms.gle (1), www.wholevillage.net (1), www.graniteuw.org (1), dashboard.nh.gov (1). Chrome pass, December 5, 2026 (one Sonnet agent for Grafton, Cornish, Unity and Rumney): 2 facts added: the SAU 48 Homeless Liaison Responsibilities sheet (a scan read as an image; it names the SAU assistant superintendent as liaison) and the library's calendar (Family Story Time Mondays from December 7, 2026, Holiday Tea December 14, no Summer Reading dates). gotlunchrumney.com does not load, and Russell's page has no link to 2025-26 minutes.
