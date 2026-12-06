# Mason: Research for Ask NH Education Facts

Cited facts and figures for answering Mason, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Mason is a Hillsborough County town on the Massachusetts line (about 1,450 people in the Census estimates) with its own one-district SAU, SAU 89. The Mason School District runs Mason Elementary School (preschool to grade 5; about 100 students) and votes on its budget by official ballot after a deliberative session. Mason sends its students in grades 6 to 12 to Milford Middle School and Milford High School (with Milford's Applied Technology Center) on tuition, with Mason providing the buses; it left Mascenic Regional in 2009. (The questions arrived in a file named "msaon"; every profile describes Mason.)

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `mason-elementary-day-and-families.md` | Public Preschool Programs by District; Kindergarten Entry Age Cutoff by District; School Hours, Care, Calendar and Absences; School Meals, Prices and Applications; How Schools Reach Families; School Buses, Routes and Storm Closings; Building Security, Drills and Emergency Plans; Volunteering, Donating and Partnering With Schools; Curriculum, Reading Instruction and Local Tests | 12 | 63 | 5 | 5.5 MB |
| `mason-elementary-learning-and-support.md` | Classrooms, Grade Groupings and Staff; Curriculum, Reading Instruction and Local Tests; Enrichment and Advanced Learners; Special Education Services in the District; Counseling, English Learners and Student Support; Bullying and Conduct Policies; Devices, Technology Rules and Phones; School Buildings, Repairs and Capital Funds; PE, Outdoor Learning, Skiing and School Sports | 15 | 66 | 1 | 3.5 MB |
| `milford-middle-and-high-from-mason.md` | Moving Up to Milford, AP, Jobs and Preparing for College; Mason's Milford Buses, Delays and Rides After School; Student Driving and Parking at Milford High; The Milford/Mason Tuition Agreement: Tuition, Buses, Equal Treatment…; IEPs and 504 Plans for Mason Students at Milford; Mason Students and Milford's Applied Technology Center; Bullying Rules at Milford High for Mason Students; Phones at Milford High; Mason Elementary's and Milford's 2026-27 Calendars | 13 | 44 | 2 | 2.4 MB |
| `money-and-governance.md` | The budget; Why Milford tuition rose; Open enrollment; Say at Milford; Building and bond; Reserves | 10 | 50 | 6 | 4.6 MB |
| **Total** | | **50** | **223** | **14** | **16 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.04 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Mason"`): 223 facts, 14 tables, 14 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 38 partial, 22 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Mason 185, district Milford 19, town Mason 12, sau 89 3, town Milford 3, (no place) 1.
- **Pending facts:** 5 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 16 MB; each is under 100 MB.
- **Quotes:** 575 of 582 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Mason Elementary's October 8, 2026 Windy Hill field trip for preschool through grade 5 cost families $10 a child, down f… (`mason-elementary-learning-and-support.md` fact 1) | `raw/learning/sau89-principal-newsletter.txt`: every figure in the fact found in the saved copy |
  | Mason Elementary sends delay, closing and early-release notices as an Alma automated call, on WBZ-TV and WMUR-TV, on the… (`mason-elementary-day-and-families.md` fact 4) | `raw/day/sau89-schedule-changes-closings.txt`: every figure in the fact found in the saved copy |
  | SAU 89's Section 504 page names its Section 504 Coordinator (phone 603-878-2962, extension 17), tells parents who think… (`milford-middle-and-high-from-mason.md` fact 6) | `raw/milford/sau89-504.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 48 facts have every figure there; 9 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 37 derived facts were skipped.
- **Unmatched figures (main session):** figures of four or more digits that the script could not find in the cited copy were searched for in the town's other raw copies; the ones that stayed unmatched were traced by hand and none was wrong: $1,199.10 (the E-rate record prints 1199.1) and $288,328 (the posted budget prints 288,327.75). Percentages and rates under four digits were not checked.

## Premises checked

| Question says | What the sources show |
|---|---|
| "Mason's open enrollment option" exists (P3.3) | Yes, since March 2026. Mason's page gives the caps (1 student in K-5, 8 in grades 6-12 outbound), and says to contact the superintendent for an open slot. The August 24, 2026 board minutes… |
| A budget "past $4.2 million" with "around 100" children (P4.1) | Correct: $4,224,351. About 106 children attend Mason Elementary (site data), but the budget also pays tuition for 87 students at Milford and their buses, and special education tuition… |
| An "1870 school building" and a possible big bond (P4.3) | Partly. The school's own page says the building "has stood ... since 1870", and a 2009-10 addition roughly doubled it (the state approved a $4,937,153 project); that addition's debt is… |
| A say on the Milford board (P7.2) | No seat or vote (Ledger-Transcript, 2024; Milford's board is elected by Milford voters). Mason's channels are the contract, IEP teams and a Milford High student member on Mason's board. |
| "The open enrollment cap going up to 10% for middle and high school" (P10.1) | Not a state change. It is Mason's own 2026 vote: the board's signed article said 5%, and the February 7, 2026 deliberative session amended it to 10%. The statewide open enrollment bills… |
| "Tapping the capital reserve fund this year" (P10.2) | Correct for the tuition reserve: the board said at its January 12, 2026 hearing it would use $80,000 to offset part of the tuition rise. The district hasn't published the tax effect… |
| Merging "back into Mascenic" (P11.1) | No such talk found. Mason left Mascenic in 2009 after votes in 2003 to 2008 and a fight with the state; enrollment at Mason Elementary is growing. The board chair wrote in 2025 that it… |
| A charter in Nashua (P12.2) | The Academy for Science and Design is a Nashua charter; Mason's page says families provide transportation for charter, private and school choice, and ASD's FAQ says only Nashua residents… |
| Milford tuition "spiked", "a bigger sixth-grade class or a higher per-pupil rate" (P14.1) | Both: students 82 to 87 and rate $15,761 to $16,392 (+4.0%, a yearly contracted rate rise, not a new Milford increase). |
| "Sharing superintendent services with Wilton or New Ipswich" (P14.2) | Neither district shares one: Wilton-Lyndeborough (SAU 63) and Mascenic (SAU 87) are one-district SAUs. Mason shared SAU 63's superintendent until 2009. Mason's superintendent is also its… |
| The proposed versus the default budget at the deliberative session (P14.3) | The 2026 session sent every article to the ballot as written except Article 7 (open enrollment, 5% amended to 10%); the default budget was $36,914 below the proposed budget, though the… |
| Two siblings at two high schools (P19.3) | Allowed within the caps, but no sibling rule was found; Mason's outbound slots are counted by grade group for all students. |
| A stepson 50/50 between Mason and Brookline (P20.1) | Mason's policy JFAB says the parents agree in writing on one district; the district of residence follows RSA 193:12. |

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.masonnh.us (4), 4.files.edl.io (3), www.sau89.nh.gov (2), www.wadleighlibrary.org (1), masonpubliclibrary.org (1), app.tryplayground.com (1), ftp.granit.unh.edu (1), drive.google.com (1), www.education.nh.gov (1), ledgertranscript.com (1). Chrome pass, December 5, 2026 (one Sonnet agent for Greenfield, Temple, Lyndeborough and Mason): 15 facts added. Mason's August 24 and October 19 minutes and November 16 agenda (Wilton-Lyndeborough told Mason it could take any number of students at about $15,000 tuition; three Mason students use outbound open enrollment; a December 14 SAU budget hearing); the Healthy Kids listing; the SAU 89 events calendar (Band and Violin sessions); policies JLDBA, JLCK, IHBAA, JH, IC and ICA; and the library hours and Recreation Committee page. Scanned policies and minutes were read with on-device text recognition. Corrected: the P8.2 premise that Mason has no band no longer holds. Still open: Mason's November 5 School Club minutes, the EFD meal charge policy and the November 16 board minutes (not posted).
