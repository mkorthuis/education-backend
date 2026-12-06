# Temple: Research for Ask NH Education Facts

Cited facts and figures for answering Temple, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Temple is one of nine towns in the Contoocook Valley School District (ConVal, SAU 1). The district runs Temple Elementary School in town (kindergarten to grade 4; about 35 children), South Meadow School in Peterborough (grades 5–8, where Temple's older students go) and ConVal Regional High School in Peterborough (grades 9–12) with the Region 14 Applied Technology Center. Temple's voters ended a ConVal withdrawal study in August 2025.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `conval-high-and-region-14-from-temple.md` | Temple Students at ConVal High, College Prep, Science, Outside…; Trades Hours, Where Classes Meet, and Nearby Centers From Temple; Suicide Prevention Duties, Military Recruiters and ASVAB at ConVal…; ConVal High's Attendance, Truancy and Make-Up Rules; The Monadnock Job & Career Fair; Quiet Clubs, Robotics and Coding Classes, and the Absence of…; ConVal High's Graduation, Dropout and Truancy Counts Beside the…; New Hampshire's Learn Everywhere Rules; How Registered Apprenticeships Work in New Hampshire | 10 | 33 | 5 | 8.1 MB |
| `money-and-governance.md` | Cost per child; Closing Temple Elementary; The building; Temple's tax bill; If another town leaves; Temple's study; Temple's say; Scores and ratings; Young families | 10 | 49 | 7 | 2.7 MB |
| `south-meadow-calendar-and-choices-from-temple.md` | Temple's Buses, Rides and the Late Bus; What Transportation Costs in ConVal's Budget; Staff Days, Early Release and How the Calendar Is Made; IEPs and 504 Plans at the Move From Temple Elementary to South Meadow; Homeschool and EFA Families in Temple and ConVal Classes, Band and…; Moving a Child to Another ConVal Elementary School, Open Enrollment…; Temple Students' Numbers at South Meadow; South Meadow's Sports and Clubs for Temple Students; Feedback and the Shared Morning Bus at South Meadow | 11 | 47 | 3 | 0.6 MB |
| `temple-elementary-and-families.md` | Temple Elementary's Day, Early Arrival and Care Before and After…; Child Care and Preschool Near Temple; No Preschool at Temple Elementary: First Friends at Four Other Schools; Kindergarten Entry Age Cutoff by District; Kindergarten Registration by District; Kindergarten Day Length by District; Three Classrooms, Shared Specialists and the Nurse at Temple…; Special Education and Reading Help at Temple Elementary; Counseling, a Welcoming School and Who Attends Temple Elementary | 17 | 60 | 4 | 4.4 MB |
| **Total** | | **48** | **189** | **19** | **16 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.32 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Temple"`): 189 facts, 19 tables, 19 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 29 partial, 30 full, 1 data only.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Contoocook Valley 123, town Temple 61, (no place) 5.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 16 MB; each is under 100 MB.
- **Quotes:** 437 of 481 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | ConVal policy JF (adopted January 6, 2026) says students may attend district schools part time, with part-time meaning n… (`south-meadow-calendar-and-choices-from-temple.md` fact 3) | `raw/middle/policies/conval-policy-JF.txt`: every figure in the fact found in the saved copy |
  | The consultant found that bus runs ending at Temple Elementary took about 40 minutes in the morning in 2023, estimated t… (`money-and-governance.md` fact 5) | `raw/money/prismatic/prismatic-ch5-extracts.txt`: every figure in the fact found in the saved copy |
  | Article 3 of the 2026 warrant, which the School Board recommended, created an Open Enrollment Expendable Trust Fund with… (`south-meadow-calendar-and-choices-from-temple.md` fact 4) | `raw/middle/minutes/conval-warrant-2026-articles-1-and-3-excerpt.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 18 facts have every figure there; 7 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 68 derived facts were skipped.
- **Unmatched figures (main session):** figures of four or more digits that the script could not find in the cited copy were searched for in the town's other raw copies; the ones that stayed unmatched were traced by hand and none was wrong: $134,365 in `money-and-governance.md` (printed on page 5-9 of the Prismatic study; it is in the saved page image, not in the text copy). Percentages and rates under four digits were not checked.

## Premises checked

| Question says | What the sources show |
|---|---|
| "Every few years there's talk about closing Temple Elementary" (P1.2, P14.3) | Partly right. The 2023 consultant's plan named it and the 2024 article to allow closing it failed (45% yes district-wide; Temple 10%). The chair of the withdrawal study committee said on… |
| "about 35 kids" (P2.1) | Right: 37 on November 1, 2026 (8 in kindergarten, 29 in grades 1 to 4, with grades 1/2 and 3/4 combined); the site shows 35 in 2024-25 and the withdrawal committee 32 for 2025-26. |
| Francestown "or other towns" may pull out (P2.2, P17.3) | Only Francestown is leaving (July 2027). Dublin's 2025 article failed and Temple's study was dropped. ConVal's estimate for Temple is +3.76% to +7.93% of its school tax; no estimate exists… |
| The budget "keeps going up every March" with fewer kids (P2.3) | The operating budget rose every year (1.35%, 6.34%, 4.62%, 1.43% for 2023-24 to 2026-27), but the amount raised from taxes fell 3.55% in 2025-26 (Peterborough's file). Temple's local… |
| "Temple voted to rescind the ConVal withdrawal study last year" (P6.1) | Right: by voice vote on August 18, 2025 (no count recorded), after a first meeting set for May 27 was cancelled. "Dead for good" is not something any source says; a new study would need a… |
| One seat of 13 (P6.3) | Right: Temple, Bennington, Dublin, Francestown, Greenfield, Hancock and Sharon have one each, Antrim two and Peterborough four. |
| "ConVal is why rents and property taxes keep climbing" (P10.1) | School taxes were about 70% of Temple's rate every year (69.6% in 2026, **derived**), so schools are most of a bill, but the town's rate fell sharply in 2024 (revaluation) and again… |
| "Why didn't Temple go through with leaving" (P10.2) | The study ended because no resident came forward to organize a district and three of the 32 petitioners who came to a Select Board meeting did not want to serve or to withdraw; the… |
| The ConVal warrant comes "before Town Meeting in March" (P14.1) | Different meetings. ConVal's budget is voted by official ballot at each town's polls (Temple Town Hall) on the second Tuesday of March, after a deliberative session on February 2, 2027;… |
| Temple's "school ratings" (P17.1) | GreatSchools shows Temple Elementary as "Currently unrated"; ConVal High is 8 of 10, Peterborough Elementary and South Meadow 6; Jaffrey's schools are 3, 4 and 9. |
| "Has ConVal fixed its math and reading scores" (P20.1) | Mixed: all-grades results are up since 2022, but ConVal High's grade 11 math is down (39% in 2022, 19% in 2026) while the state's fell less (37% to 30%). |
| Young families head "toward Milford and Amherst" (P20.3) | Not shown by resident public school counts: from 2013-14 to 2025-26 Milford's fell 26.6% and Amherst's 4.6%, Temple's 35.9%. The counts don't show where families move. |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Keene file `middle-high-and-career-center.md`:** ConVal's catalog lists the Cheshire Career Center's programs as open to ConVal students, including Animal Science, Horticulture and JROTC; Keene's own materials say the center serves Keene, Fall Mountain and Monadnock students and place Animal Science and JROTC at Fall Mountain (cte-center-programs 3, 5 here).
- **Agent 1 (`temple-elementary-and-families.md`):** the withdrawal report's Appendix H lists Temple Elementary's staff: a teaching principal, an administrative assistant, a kindergarten-and-grade-1 teacher (14 students), a grade 2-3-4 teacher (13 students), a special educator, 2 special education paraprofessionals and a nurse, with shared art and music at .17, wellness at .5 (shared with Hancock), a school counselor…
- **Agent 2 (`south-meadow-calendar-and-choices-from-temple.md`):** the 2023 consultant's note that Temple, Dublin, Hancock and Francestown have the longest district bus routes and its figure of about 40 minutes for the first pickup on the Temple Elementary run are in district-consolidation-history fact 5 (P9.2, P14.2). Prismatic's regular-education busing cost was $1,076,407 in 2022-23 for 1,135 assigned riders…
- **Agent 3 (`conval-high-and-region-14-from-temple.md`):** ConVal High's grade 11 math results (19% proficient in 2026, down from 39% in 2022) are in district-school-results-compared fact 2 (P3.1, P3.3, P12.3); GreatSchools shows ConVal High at 8 of 10 with a college readiness rating of 8 (raw/money/gs/greatschools-68-Conval-Regional-High-School.txt).
- **Francestown's agents (`town/Francestown/money-and-fisd-finances.md`, `fisd-governance-staff-and-services.md`):** the Francestown Independent School District's plan, the tuition agreements and the December 12, 2026 vote are theirs and were not yet written; this file cites Peterborough's facts for the withdrawal date (July 2027) and the study's estimate. When their file is posted, its tuition terms may change the…
- **Dublin's agent 5 (`town/Dublin/private-schools-efas-and-special-education-choices.md`):** Temple's EFA-eligible students (26 in the November 2026 feed) are in Hancock's table conval_towns_efa_2026_27; the EFA program's effect on ConVal's state aid is theirs (P2.3 raised it only as part of "fewer kids").
- **Agent 1 (Temple Elementary, `temple-elementary-and-families.md`):** the Temple bus times in this file (district-transportation 1, 4–5 and the table) give Temple Elementary's arrival at 8:17 and 8:20 and the afternoon departure at 3:25 (P9.2, P15.2); the earliest elementary pickup is 7:30 a.m. The special education teacher opening at Temple Elementary on ConVal's job board (Antrim…
- **Agent 3 (ConVal High, `conval-high-and-region-14-from-temple.md`):** Temple's late bus serves South Meadow at 4:15 and ConVal High (stop "CV"); the Temple stop is the Temple Store (district-transportation 7–8). The state's calendar alignment rule for Region 14 is in district-school-day-and-calendar 3–4 (policy IC), and mud-season attendance is policy IC (district-school-day-and-calendar 6) and EBCE, which agent…
- **Agent 4 (`money-and-governance.md`):** transportation in the budget (district-budget-and-cost 1–3) and Temple's committee's transportation findings (district-transportation 11) bear on P14.2 and P1.2; Temple's June 2025 enrollment figures (109 students in K–12: 32 at TES, 6 at other ConVal elementary schools, 36 at SMS and 35 at ConVal High, plus 4 in preschool) are in district-attendance-zones-and-transfers 2;…
- **Dublin's agent 5 (`private-schools-efas-and-special-education-choices.md`):** the drive times to The Well School and High Mowing from Temple are in the table temple_drive_to_schools_2026_12; High Mowing's own site returned 403 to automated requests.
- **South Meadow, buses and choices from Temple (south-meadow-calendar-and-choices-from-temple.md):** the two Temple Elementary bus runs (Bus 13: first stop 7:30, school 8:17; Bus 15: first stop 7:50, school 8:20; afternoon end 4:03 and 3:57) are summarised in raw/elementary/conval/tes-bus-runs-2026-27-summary.txt without house numbers, from the sheets linked at…
- **Money and governance from Temple (money-and-governance.md):** TES had 37 students on October 1 and November 1, 2026 in three classes against Policy IIB's guidelines (table here); the special education teacher opening (JobID 2819, $52,000 to $72,175, open since July 31, 2026); in the federal 2023-24 data Temple Elementary had 5.6 full-time-equivalent teachers (Peterborough's raw/money/crdc file); the Healthy Kids…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.education.nh.gov (3), tes.conval.edu (2), khs.keeneschoolsnh.org (1), my.doe.nh.gov (1), cvhs.conval.edu (1), www.revenue.nh.gov (1), app.sos.nh.gov (1), education.nh.gov (1), www.highmowing.org (1), drive.google.com (1), app.smore.com (1), api.census.gov (1), www.healthykidsprograms.com: (1), conval-public.rubiconatlas.org (1). Chrome pass, December 5, 2026 (one Sonnet agent for Greenfield, Temple, Lyndeborough and Mason): 2 facts added: NH DOE's Learn Everywhere page (the old address no longer exists) and ConVal policy IMBA. The Cheshire Career Center pages added nothing, and Temple has no Healthy Kids listing (the page returns a 404). templenh.org shows a certificate error and was not tried.
