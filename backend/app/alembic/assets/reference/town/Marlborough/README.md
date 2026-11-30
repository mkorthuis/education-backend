# Marlborough: Research for Ask NH Education Facts

Cited facts and figures for answering Marlborough, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Marlborough's students attend Marlborough School in town (preschool to grade 8; about 165 students) in the Marlborough School District (SAU 29, with Keene, Chesterfield, Harrisville, Marlow, Nelson and Westmoreland), then Keene High School (grades 9–12) on tuition under the Keene AREA agreement, with the Cheshire Career Center.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `keene-high-from-marlborough.md` | Marlborough's High School Arrangement With Keene High; How Big Keene High Is for Marlborough Students; Orientation, Shadowing, AP and Who Pays for College Courses; Marlborough Students and the Cheshire Career Center; How Marlborough Students Score at Keene High; Counseling, Financial Aid and Scholarships for Marlborough Graduates; Vaping, Bullying and Conduct at Keene High; Marlborough Parents' Voice at Keene High; A Home-Educated Marlborough Student Entering Keene High | 11 | 38 | 7 | 1.7 MB |
| `marlborough-school-and-families.md` | Marlborough School's Preschool; Child Care and Preschool Near Marlborough; Marlborough School's Day, After-School Care, Early Release and…; Marlborough School's Primary Classes and Support Staff; Reading Help, Title I, Tutoring and Summer School at Marlborough…; Marlborough School's Meals, Prices and Free and Reduced-Price…; Supplies, Trips and Sports Costs at Marlborough School; Report Cards, the PowerSchool Portal and How Marlborough School…; Newcomers, Registration and the Health Office at Marlborough School | 15 | 75 | 4 | 1.5 MB |
| `marlborough-school-support-and-choices.md` | Shop and hands-on classes (P2.2); Scores against Keene and Chesterfield (P3.1); Advanced math for a 5th grader (P3.2); Speech and support staff (P5.1); SAU 29 and IEP meetings (P5.2); Homeschool soccer and band (P7.1); EFA portfolio and the town (P7.2); Counselor and family stress (P8.3); Clubs and sports in grades 6–8 (P10.1) | 14 | 57 | 4 | 4.9 MB |
| `money-and-governance.md` | The budget and the "11%"; Open enrollment; Keene High; Special education; Voting; SAU 29 | 12 | 65 | 9 | 4.4 MB |
| **Total** | | **52** | **235** | **24** | **12 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.3 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Marlborough"`): 235 facts, 24 tables, 24 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 35 partial, 24 full, 1 data only.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Marlborough 176, district Keene 20, town Marlborough 19, sau 29 14, (no place) 3, town Keene 2.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 12 MB; each is under 100 MB.
- **Quotes:** 644 of 684 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Marlborough's proposed 2026-27 budget carries $138,902 in salary and benefits for a speech pathologist (up 6.80% from $1… (`marlborough-school-support-and-choices.md` fact 2) | `raw/middle/budget/mlb-district-meeting-handout-2026-27.txt`: every figure in the fact found in the saved copy |
  | Under policy EFAA, an elementary student at Marlborough who asks for a meal gets one whatever the account balance, the e… (`marlborough-school-and-families.md` fact 5) | `raw/elementary/policies/marlborough-policy-EFAA.txt`: every figure in the fact found in the saved copy |
  | Marlborough School District's home education policy IHBG (adopted June 17, 2024) still describes a yearly evaluation and… (`marlborough-school-support-and-choices.md` fact 6) | `raw/middle/policies/IHBG.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 44 facts have every figure there; 13 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 47 derived facts were skipped.
- **Done in review:** Keene's Career Center program table now carries a note that its principal told Marlborough's board TV production and criminal justice were removed and computer science cut, while the catalog still lists TV and Film.

## Premises checked

| Question says | What the sources show |
|---|---|
| Keene High is "massive" against a tiny school (P2.1) | KHS's principal gave its total enrollment as 1,163 on October 19, 2026 (the site's October 1, 2024 count is 1,280). Marlborough has 71 residents in grades 9–12 (2025-26), about 6% of KHS… |
| A morning bus "out on Jaffrey Road" (P2.3) | Marlborough's only posted bus sheet is headed for the 2025-26 year. On run MO-02 it lists stops on Jaffrey Road from 7:14 to 7:52 a.m. Keene's 2026-27 KHS sheet lists only three… |
| A "late bus after sports" (P2.3) | None posted. Both Marlborough sheets show only the regular afternoon runs (3:38 and 3:40 p.m. departures on the 2026-27 sheet) (district-transportation 4). |
| "Nursing" classes at the Career Center (P6.1) | There is no nursing program. Health Science Technology (first course grade 11) leads to eligibility for the state nursing assistant (LNA) license; no CCC course opens in grade 9, and most… |
| An "afternoon lab at Keene High" (P6.2) | The Career Center is at KHS's own address, 43 Arch Street, so a lab is on the KHS campus; no separate Career Center bus was found, and the Marlborough runs leave KHS at 3:38 and 3:40 p.m.… |
| Putting a homeschooled 9th grader "back into public school" needs a placement process (P7.3) | KHS is the assigned school for Marlborough residents, so no application is needed; the family registers with KHS Main Guidance and the principal decides placement… |
| A "shadow day or transition program" (P9.1) | KHS's handbook says student guests, including "students shadowing for the day," are not allowed on campus. The AREA plan promises counseling for sending districts' grade 8 pupils, and KHS… |
| Marlborough kids may not get "the exact same shot" at AP (P9.2) | The written rules are the same: Marlborough's AP policy adopts Keene's, and Keene's says any student who wishes to take advanced or AP classes "should be permitted to do so"… |
| Marlborough parents "don't vote on Keene's school board" (P15.1) | True: no one in Marlborough votes for Keene's board. The AREA plan gives the sending districts, together, one voting representative on each standing committee of Keene's board for advisory… |
| The district covers dual enrollment (P15.3) | No posted rule or budget line does. The state-funded Governor's Scholarship pays for two courses a year, Keene's catalog adds $150 a course after that, Keene Policy IMBC says students or… |
| Voters "capped open enrollment at one kid" (P3.3) | Right for students coming in, not for students going out. The warrant said ten incoming and 0.0% outgoing; the March 3, 2026 meeting cut incoming to one (amendment by the board chair,… |
| A school tax rate "jump around 11%" on a budget up 4% (P4.1) | Fits the March 2026 projection (school property tax +11.23% against a budget +5.27%, 4% net by the board), but that was a projection: on November 16, 2026 the district said the actual… |
| "The state keeps cutting aid to small towns" (P4.2) | The district's budget line for adequacy aid fell 22.29% ($346,021) for 2026-27, but the line was a November 2025 estimate: the site's FY2027 grant is $1,462,807, $256,377 higher (derived),… |
| A "$7.38 million budget" (P4.3) | Right: $7,381,122 (budget fact 1). |
| "about 160 students" (P11.1) | Close: 164 in 2024-25 (site), 151 on October 1, 2025, 153 including pre-K in January 2026 and 144 on September 25, 2026 (town-community-profile fact 1). |
| Concord is "dumping" special education and EFA costs on small towns (P12.1) | The sources show what each side says, not who is right: the board says the state pays only part of special education costs it owes (about 66 cents per dollar, said in January 2026; the… |
| "Merging with Keene or Monadnock" if enrollment drops another 20 (P12.2) | No merger or closure discussion was found for Marlborough. State law since October 8, 2026 requires a majority vote in every town a school serves to close it. A 20-student drop has… |
| Paying SAU fees "when we only have one school building" (P12.3) | The SAU line is $246,314; state law requires every district to be served by an SAU providing superintendent services, and SAU 29 lists a business office, HR, payroll, student services and… |
| A March "school district meeting" and "vote by ballot instead" (P14.3) | The March 2026 meeting drew about 25 members of the public; the budget was voted by voice vote (in 2025 by secret ballot on request). Officers are elected by ballot a week later. Ballot… |
| Westmoreland and Nelson as comparisons (P18.1) | Westmoreland is lower ($22,218, 10.9% below Marlborough's $24,942) and Nelson higher ($26,634, 6.8% above) in 2024-25 (budget fact 11). |
| "The town passed that petition article" (P18.3) | The school district's voters passed it (voice vote, March 3, 2026), not the town meeting; it is advisory and asks the district to send the result to the Governor and legislators… |
| Turnover "compared to Chesterfield or Harrisville" (P17.2) | No turnover rate is published; the federal 2023-24 data give Marlborough 18 FTE teachers (none in their first year, 2 in their second) but an inconsistent retention count (staff fact 1). |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Keene High agent (`keene-high-from-marlborough.md`, P2.1, P6.1, P9.2, P14.2, P15.x):** the Marlborough board heard two Keene High "status of students" presentations. On October 19, 2026 the Keene High principal said enrollment is 1,163, ten teacher positions were cut, counseling is staffed for 1,500 students against about 1,100, Cheshire Career Center classes are full, computer science, TV production and criminal…
- **School day and families agent (`marlborough-school-and-families.md`, P1.2, P5.3, P20.3):** on November 16, 2026 the superintendent said he would ask the Keene YMCA about busing Marlborough students to an after-school program there; on June 15, 2026 the food service report gave 51.01% free and reduced-price students (up from 45.83%), a 25-cent increase in paid breakfast and lunch prices, and a local organization…
- **Learning, special education and choices agent (`marlborough-school-support-and-choices.md`, P3.1, P3.2, P5.1, P5.2, P7.1, P7.2, P20.1):** the 2026-27 budget adds a $20,250 "Bilingual" line and the board was told English learner services will be bought at 20% of a Chesterfield employee (raw/money/mlb-district-meeting-handout-2026-27.txt; mlb-minutes-2025-12-15.txt); the middle school schedule added a rotating…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: drive.google.com (5), mlb.sau29.org (4), docs.google.com (2), www.education.nh.gov (2), frostfree.org (2), www.keenefoodservices.com (1), education.nh.gov (1), www.winnacunnet.org (1), www.revenue.nh.gov (1), www.marlboroughnh.gov (1). Not yet opened in a browser. Browser pass November 29, 2026: the school pages and Google slides were tried in Chrome (not readable); see each file's Not retrieved.
