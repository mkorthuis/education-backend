# Ashland: Research for Ask NH Education Facts

Cited facts and figures for answering Ashland, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Ashland's students attend Ashland Elementary School (kindergarten to grade 8) in the Ashland School District, which is in SAU 2 (with Inter-Lakes in Meredith), then Plymouth Regional High School (grades 9–12) in the Pemi-Baker Regional School District (SAU 48), with the career programs at Plymouth Regional and the Huot Center in Laconia nearby.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `ashland-elementary-and-families.md` | Ashland Elementary's School Day, Care and 2026-27 Calendar; AES Buses, Village Stops, Walkers and Snow-Day Decisions; How AES Reaches Families: ALMA, Newsletter, Updates and Alerts; Counseling, Student Support and Enrolling a Guardian's Child at AES; Reading Help, Title I and Local Tests at AES; Preschool at Ashland Elementary and Nearby; Kindergarten Registration by District; Kindergarten Entry Age Cutoff by District; Kindergarten Day Length by District | 17 | 74 | 5 | 11 MB |
| `ashland-grades-5-8-support-and-choices.md` | Grade 5, Class Groupings, Teachers and Aides at Ashland Elementary; Ashland Elementary's Math and Reading Results Beside New Hampshire's…; Math Help, Testing and Extra Support at Ashland Elementary; Algebra, World Language, Robotics, Music and Clubs at Ashland…; Ashland Elementary's 8th Graders and the Move to Plymouth Regional…; Student Support, Counseling and Behavior Help in the Middle Grades…; Bullying, Behavior Steps and Discipline Counts at Ashland Elementary; Phones for Grades 5 to 8 at Ashland Elementary;… | 15 | 79 | 7 | 12 MB |
| `money-and-governance.md` | Budget; Taxes and aid; Governance; Open enrollment and tuition; Building | 13 | 67 | 11 | 0.6 MB |
| `plymouth-regional-from-ashland.md` | Getting From Ashland to Plymouth Regional High; Football, Track and Sports Registration for Ashland Students at…; From Ashland Elementary to Plymouth Regional: Size, Transition,…; Career and Technical Options for Ashland Students: The PRHS Center…; What PRHS's 2026-27 Budget Carries for Career and Technical Programs; PRHS's Outside Counselor List; Ashland Elementary's State Test Results, 2019 to 2026; PRHS Results, Scholarships and the Data PRHS Owes Ashland | 8 | 34 | 6 | 7.7 MB |
| **Total** | | **53** | **254** | **29** | **31 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.5 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Ashland"`): 254 facts, 29 tables, 29 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 33 partial, 27 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Ashland 195, district Pemi-Baker Regional 24, town Ashland 13, sau 2 6, (no place) 5, district Mountain Village Charter School 3, district Sant Bani School 3, district Holderness School 1.
- **Pending facts:** 3 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 31 MB; each is under 100 MB.
- **Quotes:** 661 of 728 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Ashland Elementary's Winter Recreation program has sent students skiing and snowboarding at Waterville Valley, skating a… (`ashland-grades-5-8-support-and-choices.md` fact 4) | `raw/middle/ashland-annual-report-2025-excerpts.txt`: every figure in the fact found in the saved copy |
  | Ashland Parks and Recreation runs an After School Program from 2:30 to 5:00 p.m. Monday to Friday on school days at the… (`ashland-elementary-and-families.md` fact 1) | `raw/elementary/ashland-parks-recreation-page.txt`: every figure in the fact found in the saved copy |
  | On October 14, 2026 SAU 2 posted a one-year, grant-funded Executive Director job for a "Consortium with Lakes Region Pub… (`ashland-grades-5-8-support-and-choices.md` fact 9) | `raw/middle/sau2/sau2-consortium-executive-director-posting.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 29 facts have every figure there; 25 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 81 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| Ashland pays "so much per kid" at the elementary school and may lack a "fair say" on the Pemi-Baker board (P2.3) | Ashland's elementary cost per pupil ($27,494 in FY2025, 16.8% above the state elementary average, derived) is set by Ashland's own board and voters, not by Pemi-Baker, whose high school… |
| A school budget "over $5 million" with "only around 150 kids" (P3.1) | Correct. The voted 2026-27 budget is $5,081,357, of which $250,000 is grant and food service money; the school reported 138 students on November 3, 2026 (149 in June, 136 to 149 this year). |
| A school district tax cap might pass (P3.2) | It did not reach 60% in Ashland (513 yes, 366 no, 58.4%, unofficial) or SAU 2 (57.8%). The board prepared plans for both outcomes. |
| Ashland's cost per student is "way above" the state average (P3.3) | Correct but narrower than it sounds: $27,494 against $23,533 for state elementary schools in FY2025 (+16.8%, derived), and below Holderness ($30,093) and Inter-Lakes ($33,271). |
| The state "cut back" Hold Harmless aid (P6.1) | Partly. The hold harmless grant fell from $149,585 to $119,668 in FY2026 and stays there in FY2027, 80% of the FY2025 amount by law (RSA 198:41, III), and it steps down again from FY2028.… |
| Out-of-town students under open enrollment would pay tuition covering costs (P6.2) | Ashland's tuition rate ($31,613.03 for 2026-27) is set from its average cost per pupil, but under state open enrollment law the sending district pays at least 80% of the sending district's… |
| A gym roof and fire alarm problem that could bring a bond vote (P6.3) | Partly. The November 19, 2026 work session named the need for a new fire alarm system and a new gym roof; no cost, bond article or vote appears yet, the district has no debt, and a bond… |
| Seasonal owners may vote on school budgets if "registered" (P8.2) | A person votes only where domiciled (one domicile); an owner domiciled elsewhere can't vote in Ashland, but the school tax rate is the same for all property. |
| Ashland shares a superintendent's office with Inter-Lakes although its high schoolers go to Plymouth (P8.3) | Correct. Ashland is in SAU 2 with Inter-Lakes and is the only Pemi-Baker sending district outside SAU 48; a 2016-17 study found joining SAU 48 would cost more and recommended staying in… |
| Ashland's school taxes are higher than Holderness's or Meredith's (P13.1) | Correct for the rate ($19.19 total in 2025 against $9.42 and $10.62), but Ashland raises less school tax per student; the gap comes from its property value per student. Home prices aren't… |
| Special education is "23 or 24 percent" of the budget (P17.1) | The district's own figure is 23.50% of the 2026-27 voted budget (up from 12.00% in 2011-12). It has received no state catastrophic aid. |
| The board kept discussing setting open enrollment to zero (P17.2) | Correct. The record shows discussion on January 28, February 2, October 6 and November 3, 2026, and an October 29 memo; Ashland put no article on its March 2026 warrant. |
| The Net Zero project's status and electricity savings (P17.3) | Phase 1 (envelope) money of $1.35 million (reported as $1.334 million in October 2026) had not been received by October 6 and construction is planned for 2027; $80,000 of heat pumps are… |
| "Three-hour meetings" (P20.1) | Not for Ashland's board in the 19 meetings read: median 71 minutes, longest 133. |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Plymouth's prhs-and-career-center.md:** no contradictions found. Its district-transportation 1 says the handbook and route sheet list morning pickups only, reaching PRHS "between about 6:57 and 7:11 a.m."; the Ashland handbook routes arrive at 6:52 and 7:10 and the sheet's Ashland bus prints no arrival time, so the 6:52 arrival is earlier than the range it gave. Its district-budget-and-cost 10 (pie chart, Applied…
- **Campton's plymouth-regional-from-campton.md:** its district-transportation 5 and 6 (no late bus found; the road distance from Campton Elementary) are matched here for Ashland (district-transportation 4 and 6); its table campton_grade8_and_prhs_grade11_proficiency has the same PRHS 2022-2026 rates as this file's prhs_grade11_state_test_results_2019_2026, which adds 2019 and 2021 and the scale scores.
- **Thornton's plymouth-regional-from-thornton.md:** its school-programs-after-grade-6 9 says the criteria for middle school students to take PRHS courses "are not posted"; the 2017 Ashland agreement names Algebra II and the second level of a world language for Ashland's 8th graders (school-programs-after-grade-6 6, here).

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: aesk8.org (2), ashland.nh.gov (2), www.education.nh.gov (1), jwt.nh.gov (1), www.revenue.nh.gov (1), sau2.k12.nh.us (1), sauplymouth-nh.finalforms.com (1), www.ashlandnh.org (1), www.plymouth.edu (1). 

**Browser pass, November 29, 2026 (Chrome):** read the NH DOE approved charter list (added town-school-options-nearby 9), the town directory, NH Employment Security's community profile (commuting and employers, added town-community-profile 3) and the AES wellness committee minutes (the listing page opened and the four files it links downloaded; added district-meals 10 and 11 and notes on 6 and 7). Not readable: aesk8.org's kindergarten registration page (it asks for a login), the DRA 2026 tax rate PDF (Access Denied; Chrome's viewer can't be read), the school's iReport profile (never finished loading), FinalForms (login), PRHS's team pages (no text posted). Details are in each file's "Not retrieved" bullets.
