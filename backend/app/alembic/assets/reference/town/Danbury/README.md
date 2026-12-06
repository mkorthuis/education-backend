# Danbury: Research for Ask NH Education Facts

Cited facts and figures for answering Danbury, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Danbury has no school open in town: Danbury Elementary School closed at the end of 2025-26, and its kindergarten to grade 4 children now attend Newfound Elementary School at Bristol, then Newfound Memorial Middle School (grades 5–8) and Newfound Regional High School (grades 9–12), both in Bristol, in the Newfound Area School District (SAU 4, now Alexandria, Bristol, Danbury and New Hampton), with the Huot Technical Center in Laconia and the Winnisquam Career Center in Tilton for career programs.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `bristol-elementary-from-danbury.md` | School Buses, Routes and Storm Closings; Roads, Sidewalks and Safe Routes Near Schools; School Hours, Care, Calendar and Absences; Kindergarten Registration by District; Kindergarten Day Length by District; Public Preschool Programs by District; Child Care and Preschool Near a Town; Local Help With Families' Costs; Recreation, After-School and Summer Programs | 15 | 37 | 5 | 0.6 MB |
| `money-and-governance.md` | Nobody has decided who gets the building.; The 2025 tax rise came before the closing, and the 2026 rate is not set.; The seat is one of five, not one of seven.; Spending per student is at the state average, not above it.; No Zoom was found for board meetings. | 16 | 55 | 4 | 0.6 MB |
| `newfound-high-and-huot-from-danbury.md` | Road Distances From Danbury Town Hall to NRHS, the Career Centers…; Huot Spots, Diesel and the Robotics, CAD and Electrical Pathway; Skiing, Ragged Mountain and Practice After a Huot Class; Ragged Mountain Resort's Gifts to Newfound Schools; World Languages, Art, Music and Activities at Newfound Regional High; Early College at Lakes Region Community College From Danbury; Newfound Regional High Next to Plymouth Regional and Merrimack Valley; Talent Search and College Help for Newfound Juniors; Bullying, Social… | 10 | 19 | 3 | 1.7 MB |
| `newfound-middle-support-and-choices-from-danbury.md` | Buses 704 and 710 Between Danbury Roads and NMMS, and No Late Bus; Tapply-Thompson Teen Night and After-School for Middle Schoolers; Whom to Call at SAU 4, 504 Grievances and Contracted Services; How a Complaint Moves Up at SAU 4; What Happens When a Lunch Account Runs Low; Field Trips and What They Cost a Family; Food, Winter Clothing and Kinship Help Near Danbury; EFAs and Proctor Academy for Danbury Families; Homework at NMMS | 13 | 33 | 2 | 1.3 MB |
| **Total** | | **54** | **144** | **14** | **4.1 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.24 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Danbury"`): 144 facts, 14 tables, 14 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 24 full, 2 with a written gap and no facts, 34 partial.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Newfound Area 90, town Danbury 42, (no place) 6, town Bristol 4, sau 4 2.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 4.1 MB; each is under 100 MB.
- **Quotes:** 387 of 435 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | No source read shows any group using the closed Danbury school: the board declared it unused on October 5, 2026, a speak… (`money-and-governance.md` fact 1) | `raw/money/minutes/newfound-2026-08-24-excerpt.txt`: every figure in the fact found in the saved copy |
  | By its own board's statements the district, not the town, carries the closed Danbury building's upkeep: a board member s… (`money-and-governance.md` fact 5) | `raw/money/minutes/newfound-2026-11-19-danbury-committee-minutes.txt`: every figure in the fact found in the saved copy |
  | Ragged Mountain Resort, in Danbury, sponsored a mural project at Danbury Elementary that the superintendent called "so s… (`newfound-high-and-huot-from-danbury.md` fact 1) | `raw/high/minutes/minutes-2025-04-14-excerpt.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 25 facts have every figure there; 6 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 65 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| The bus picks up on Route 4 early enough that the kids reach Bristol "by the bell" (P1.1) | Yes, and early. On the 2026-27 sheets route 704AM's first stop is on US-4 at 6:37 a.m. and it reaches the Bristol school at 7:26, 34 minutes before the 8:00 start (49 minutes on the bus,… |
| "Driving 20 minutes each way" from Danbury to Bristol (P1.2) | Right. From Danbury Town Hall to the Bristol school is 9.9 miles and 19.7 minutes by car (derived); from the closed Danbury school, 18.6 minutes (district-transportation 6). No midday… |
| Danbury kids might be "split up across different classrooms" (P1.3) | Not answered by any source: nothing says how they were assigned. Each Danbury grade (8 to 13 children) was smaller than one Bristol class, so none could fill a class alone (derived;… |
| "Free public pre-K at Bristol Elementary, or ... only for kids with developmental delays" (P3.2) | Neither exactly: the district's preschool is a special education program at the New Hampton school, 28.8 minutes from Danbury Town Hall, that takes other children only "to fill the… |
| "Before-school care in Bristol that opens at 6:30" (P5.1) | No school-based or TTCC before-school care was found. The state's child care listing shows a licensed Bristol group program that lists hours of 6:30 a.m. to 5:00 p.m. and school-age… |
| Danbury gets "way more snow" than downtown Bristol (P5.2) | Not checked by any source: no snowfall or elevation comparison was found. Newfound decides delays and closings for all its schools together, not by town or route; the earliest Danbury… |
| The grandson's teachers and counselor "moved over to Bristol with him" (P9.1) | Partly. The district kept the counselor and a special education case manager and 3 teaching positions in the district, and 13 of the 22 staff named on the Danbury school's site also appear… |
| A kindergarten "registration cutoff date" and in-person screening in Bristol (P10.1) | The cutoff the sources give is an age rule (five on or before September 30, no waiver; library district-practices kindergarten-entry-cutoff 75), not a registration deadline. No 2027-28… |
| Bristol's classes are "huge now that all the Danbury kids got folded in" (P10.2) | Larger than Danbury's, not huge by the state's limits. Danbury Elementary averaged 9.5 (grades 1-2) and 14.0 (grades 3-4) in 2025-26; the Bristol school averaged 16.5 and 16.5 in 2024-25… |
| The closing may have "hurt the younger kids' scores" (P15.2) | Can't be known yet. The closing came after the spring 2026 tests, the first state tests since are in spring 2027, and the state tests start in grade 3 (district-school-results-compared 1-2). |
| Danbury children will "definitely" go to Bristol or New Hampton (P16.1) | For 2026-27 the district sends Danbury's kindergarten to grade 4 children to Bristol, not New Hampton; no source promises a school for later years (district-attendance-zones-and-transfers… |
| Kindergarten may be half-day (P16.2) | Not stated anywhere: no source says full-day or half-day (kindergarten-day-length 1). |
| Parents "can still volunteer in the classroom" (P19.1) | Yes, through the district's volunteer process (form, background check, fingerprints), though two Bristol pages differ on who processes it (district-volunteers-and-partners 1-2). |
| A "free breakfast program" (P19.2) | Not for every child: elementary breakfast is $2.20 and lunch $3.60; breakfast is free to children approved for free or reduced-price meals, and reduced-price lunch is $0.40 (district-meals… |
| The district is "giving it back" to the town or trying "to sell it out from under us" (P2.1) | Neither is decided. The board declared the building unused on October 5, 2026 and sought appraisal quotes "for potential sale or lease"; one board member asked on November 9 for a third… |
| Closing the school "stopped" taxes from going up, or taxes are "the same or more" (P2.2) | Danbury's 2025 rate rose to $23.70 from $22.00 before the closing was voted; the 2026 rate, the first that can reflect the closing, is not set, and the 2026 revaluation will change it more… |
| The board closed the school "after we voted down the budget" and the tax bill "barely budged" (P4.1) | Danbury voted 134 to 225 against the budget on March 10, 2026; the budget also failed district-wide (857 to 890); the board voted 5-0 on March 16 to close the school. The 2025 bill was set… |
| The town and the school board "argue over who owns it" while someone pays to heat, insure and plow (P4.2) | The district pays (board members: "we are still responsible for maintaining it"); an unverified estimate is $92,000 a year. There is disagreement on the record but no public dispute… |
| Town groups could use "the old school gym" (P4.3) | No use of the closed building was found; the district's community-use policy covers its open buildings. The Danbury Community Center, a town-owned building, hosts weekly town programs, and… |
| Board meetings and parent-teacher nights by Zoom (P9.2) | No Zoom link or remote policy was found. Public comment may be written and is read at meetings; RSA 91-A:2, III lets a board allow members to join remotely but does not require it and… |
| How much of the bill goes to schools versus the town and county (P12.1) | 2025: schools 58.7% (local school 52.5%, state education 6.2%), town 31.1%, county 10.2% (derived); in 2024 the town report shows 61.0%, 29.4% and 9.5%. |
| SAU 4 "spend[s] so much per student" next to other Lakes Region towns with "average" scores (P12.2) | Not by the state's measure: $22,721 against $22,699 for the state, below ten of the twelve other districts compared (above Merrimack Valley and the Pemi-Baker high school). The scores are… |
| Danbury could "pull out" and tuition children to Andover or Franklin (P12.3) | Leaving is possible by law (3/5 of Danbury's voters, a plan for all 148 students, the next July 1), but it is on no ballot, Andover has no high school, and Franklin's draft open enrollment… |
| Families use the library or community center more for daytime kids' programs (P15.1) | Not testable: the latest library counts read are 2024 (165 children's visits), the library's own site lists Wednesday afternoon and Saturday hours and an undated summer reading program,… |
| The district's budget is voted "in March" with a "plain-English breakdown" somewhere (P15.3) | The district votes in two sessions (a January deliberative session and the March ballot). The nearest to a plain-English guide is the district's Warrant Articles Fact Sheet, which gives… |
| The town "gets the Danbury Elementary building back" and runs it as a daycare, a charter school or community… (P18.1) | The town does not have it; a charter school lessee would carry its direct costs; no daycare plan was found. The $92,000 carrying estimate would be about $0.53 per $1,000 of Danbury's… |
| A "single seat on the 7-town" board (P18.2) | Five seats, four towns; Danbury has one, Bristol one, New Hampton two (derived from the roll call); all are elected at large. |
| "Zero licensed daycares in Danbury" (P3.1) | Correct: none of 735 programs in the site's snapshot is in Danbury. The nearest group programs taking infants and toddlers are in Andover (17 minutes), Bristol (19 and 26) and New London… |
| Summer camp and swim lessons outside private camps in New London or Plymouth (P19.3) | The Tapply-Thompson Community Center in Bristol serves Danbury, which paid it $17,673 in 2024; no Danbury-run camp or swim program was found. Swim lessons found are at Colby-Sawyer in New… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Bristol Elementary and the move from Danbury (`bristol-elementary-from-danbury.md`, P1.2):** by car with no traffic (OpenStreetMap routing, public buildings only), Danbury Town Hall to Bristol Elementary (55 School Street) is 9.9 miles and 19.7 minutes, and the closed Danbury Elementary (20 Daffodil Lane) to Bristol Elementary is 9.3 miles and 18.6 minutes, which matches the question's "20 minutes each way"…
- **Newfound Regional High and Huot (`newfound-high-and-huot-from-danbury.md`, P5.3):** at the October 26, 2026 board meeting the Winter Enrichment presentation said "While the ski program at most would cost $185 the enrichment activity is free. Danbury students ski free," with Winter Enrichment running January 7 to February 4, student participation "an earned privilege contingent upon maintaining academic…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.townofdanburynh.com (3), townofdanburynh.com (2), des.sau4.org (2), docs.google.com (1), ireport.education.nh.gov (1), www.graniteuw.org (1), wholevillagefrc.org (1), scholars.unh.edu (1), acrobat.adobe.com (1), www.education.nh.gov (1), townofdanburynh-my.sharepoint.com (1), www.youtube.com (1), vlacs.my.site.com (1), vlacs.org (1). Chrome pass, December 5, 2026 (one Sonnet agent for Stoddard, Westmoreland, Salisbury, Danbury and Sandwich): 2 facts added: NH DOE's charter authorization page and approved-schools list (no Danbury school is on it), and iPlatform's 211 children at Bristol (19 below the district's plan of 230). The town's SharePoint budget and warrant links render as images, and the 2025 annual report on scholars.unh.edu is unread.
