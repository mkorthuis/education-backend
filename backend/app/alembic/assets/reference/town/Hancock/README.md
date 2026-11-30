# Hancock: Research for Ask NH Education Facts

Cited facts and figures for answering Hancock, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Hancock's students attend Hancock Elementary School in town (preschool to grade 4; about 70 students), Great Brook School in Antrim (grades 5–8) and ConVal Regional High School in Peterborough (grades 9–12) in the Contoocook Valley School District (ConVal, SAU 1, nine towns), with the Region 14 Applied Technology Center at ConVal High.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `conval-high-and-region-14-from-hancock.md` | 9 fact topics, 48 facts and 3 number tables.; Peterborough's and Antrim's ConVal High files are cited, not repeated; New topic proposed | 9 | 48 | 3 | 1.7 MB |
| `great-brook-support-and-choices-from-hancock.md` | Hancock's Buses to and From Great Brook School; Which Schools Hancock's Fifth Graders Go To and Who Joins Them; Visits Before Fifth Grade, and the Path to Honors at ConVal High; Math Program, World Languages, Art and Music for Hancock's Middle…; Chromebooks, Digital Skills and Coding for Hancock's Students; How Great Brook Reaches Working Parents; Bus Video, Bullying Reports and Parent Notice Under ConVal Policies; Special Education Staff at Great Brook and What Can't Be Measured; School Bus and Transportation… | 13 | 36 | 4 | 0.2 MB |
| `hancock-elementary-and-families.md` | Hancock Elementary's Day, Drop-Off, Care and Snow Days; Child Care and Preschool Near Hancock; First Friends Preschool at Hancock Elementary; Harris Center, Cornucopia and Outdoor Time at Hancock Elementary; Science, Reading Programs and Tests at Hancock Elementary; Reading Help and Special Education Staff at Hancock Elementary; Multigrade Classes and Class Sizes at Hancock Elementary; Hancock Elementary's Buses, Late Buses and Mud Season; Meals, Free Lunch Applications and Local Food at Hancock Elementary | 15 | 80 | 5 | 0.9 MB |
| `money-and-governance.md` | Hancock Elementary; The tax bill; Neighbors; Leaving ConVal; Cost per pupil and space; Governance; SAU 1; Seniors | 12 | 70 | 7 | 10 MB |
| **Total** | | **49** | **234** | **19** | **13 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.4 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Hancock"`): 234 facts, 19 tables, 19 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 23 full, 37 partial.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Contoocook Valley 160, town Hancock 65, (no place) 3, sau 1 3, town Peterborough 2.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 13 MB; each is under 100 MB.
- **Quotes:** 468 of 518 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | For help in a crisis, Hancock has a town welfare officer, who paid $7,740 in 2025 for three individuals or families (mos… (`hancock-elementary-and-families.md` fact 7) | `raw/elementary/town/first-congregational-church-helping-hands-fund.txt`: every figure in the fact found in the saved copy |
  | No ConVal or Hancock Elementary page found in November 2026 posts a First Friends application deadline, a waiting list,… (`hancock-elementary-and-families.md` fact 4) | `raw/elementary/board/keene-sentinel-2022-04-22-conval-preschool-waiting-list-excerpt.txt`: every figure in the fact found in the saved copy |
  | Hancock's 2025 public works report says the town maintains about 50 miles of road, 25 gravel and 25 asphalt, that in 202… (`hancock-elementary-and-families.md` fact 2) | `raw/elementary/town/hancock-town-report-2025-public-works-director.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 28 facts have every figure there; 7 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 68 derived facts were skipped.
- **Done in review:** a note on Peterborough's Francestown SAU fact (the plan's $192,260 is called savings in its sentence but reads as the cost of its own SAU office here; the wording is ambiguous).

## Premises checked

| Question says | What the sources show |
|---|---|
| ConVal may still be consolidating the small town schools; a kindergartener might be bussed to Antrim or… (P1.1, P13.1) | Partly. The board recommended closing four other elementary schools in 2023 (Hancock's was to be kept) and the 2024 article failed; boards then said they had no plans to close any… |
| The town's share keeps jumping with only around 70 children at Hancock Elementary (P2.3) | Right that Hancock Elementary has 70 to 73 children, but the share is not based on them: it is half Hancock's pupils in all grades (155.61) and half its equalized value. The share did not… |
| A town pulling out raises Hancock's cost and leaves shared debt (P3.1, P19.3) | Only Francestown is leaving (July 2027): Hancock +3.94% to +8.12% in ConVal's model. No estimate exists for another town. ConVal has no debt, so a leaving town's share of existing debt is… |
| An eight-elementary-school district with some buildings half-empty (P3.2) | Eight today, seven from July 2027. Hancock Elementary's 73 children fill about 47% of a 2023 consultant's floor-area capacity of 154 (**derived**); the other prototype schools, Greenfield,… |
| School warrant articles may push seniors out; is there real relief (P3.3) | Hancock has an elderly exemption ($35,000 to $75,000 off assessed value, income and asset limits), a deferral, veterans' credits and the state's relief program; 6 elderly exemptions were… |
| If closed, the town might be stuck maintaining the building (P7.3) | Per Hancock's Master Plan, ConVal owns the building and leases the land from the Town (to 2049) and maintains the building while the lease runs; at the lease's end the Town has a right of… |
| Hancock children commute to Dublin School or private arts programs (P12.3) | Dublin School exists (155 students; day tuition $48,150 in 2026-27) but no source says how many Hancock children attend it or any private arts program. 29 Hancock students are EFA-eligible… |
| Bennington and Greenfield are "right next door" (P13.3) | Right: Hancock's Master Plan lists them among its abutting towns. Their 2025 school rates are lower on the bill but, adjusted for assessment levels, higher than Hancock's (**derived**). |
| Hancock cannot run its own board and is outvoted by Peterborough (P16.1) | Hancock has its own seat on ConVal's 13-member board, elected by Hancock voters. Peterborough's 4 seats cannot carry a vote alone, and its members have often split. Leaving takes a study,… |
| The SAU central office never shrinks (P16.2) | The reported "admin support" staff stayed at 17.7 to 19.0 FTE (2016 to 2026) as pupils fell 13%; SAU management is 4.1% of the operating budget, up 4.1% for 2026-27; a 2023 consultant… |
| The bigger towns vote together (P16.3) | No pair of towns holds a majority of ballots: Peterborough 26.3%, Hancock 13.3%, Peterborough and Antrim together 38.3% (**derived**); bonds need three-fifths and Articles changes… |
| Young families may be priced out (P18.3) | Not measured. 3 or 4 new homes a year are permitted; Hancock's kindergarten-age residents ranged 4 to 16 a year; the Master Plan names affordable housing for young families as a priority;… |
| The district does not publish town-by-town results (P19.2) | Mostly right: scores are published by school; ConVal's warrant and annual report show none; "town by town reports" in development are about state aid. |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Peterborough file `Peterborough/conval-high-and-region-14.md`:** (1) cte-center-programs 1 says construction trades are at a "location to be determined"; ConVal's catalog description of Fundamentals of Construction Trades also says "This program is held at Conant High School," and Region 14's page says Mascenic, so three statements coexist (cte-center-programs 3 here). (2) Its Not retrieved item on the Clubs and…
- **Antrim file `Antrim/conval-high-from-antrim.md`:** cte-center-programs 2 says welding follows Manufacturing II; ConVal High's February 20, 2026 newsletter says welding ELO students must first complete the Automotive, Construction Trades or Manufacturing programs (cte-center-programs 5 here). Its district-transportation 9 describes the Hancock/Bennington/Antrim late bus without Hancock's stop; the sheet's Hancock…
- **New Ipswich file `New Ipswich/mascenic-high-and-region-14.md`:** its cte-center-programs 6 and 8 are cited for the building trades program (cte-center-programs 3 here); ConVal's catalog lists the classes for ConVal students at a "location to be determined" and also says Conant.
- **Antrim `great-brook-support-and-choices.md`:** its district-classrooms-and-staff 3 and district-student-support 1 show the school nurse as "TBA"; Great Brook's staff directory read on 2026-11-29 lists a school nurse, so that gap is filled. Its district-transportation 1 gives the late bus time as about 4:30 from the August 2025 newsletter; STA's late bus sheet for Great Brook shows the bus leaving at 4:15 and…
- **Peterborough `south-meadow-support-and-choices.md`:** its district-transportation 4 says the STA late bus page showed stop lists only as images; they are PDFs linked from that page (https://cvsdtransport.wixsite.com/mysite/late-buses), now read here for the Great Brook and the South Meadow Hancock stops. Its district-homeschool-access 6 (ConVal's Home Education page) was re-checked on 2026-11-29 and is unchanged…
- **Hancock Elementary and families (hancock-elementary-and-families.md):** the 2023 consultant's report (Chapter 5, page 5-11) says "The current HES AM run 11 takes 55 minutes" for the first pickup to school, and suggests assessing "before and afterschool programming at GES and HES" (raw/money/prismatic/prismatic-ch5-conclusions.txt; P6.2, P20.1, P1.2). Chapter 2 gives HES's 2022-23 class sizes (grades 1-2 average…
- **Great Brook and the grades 5-8 questions from Hancock (great-brook-support-and-choices-from-hancock.md):** ConVal's board member for Hancock asked in October 2026 whether a K-8 school was possible in the middle school review (district-consolidation-history fact 7; P4.2). Hancock's resident students in grades 5 to 8 were 12, 17, 13 and 9 in 2025-26 (district-school-results-compared fact 3; P4.2, P15.1).
- **ConVal High and Region 14 (conval-high-and-region-14-from-hancock.md):** Hancock voters' record on the $500,000 and $425,000 building reserve articles (81% and 78% yes) and the German program open enrollment article (79% yes) is in table hancock_conval_votes_2024_2026.

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.hancocknh.org (5), education.nh.gov (2), hes.conval.edu (2), conval.edu (2), conval-public.rubiconatlas.org (1), www.fdmealplanner.com (1), hancocktownlibrarynh.wordpress.com (1). Not yet opened in a browser. Browser pass November 29, 2026: the town, library, school and NH DOE pages were tried in Chrome; see each file's Not retrieved.
