# Holderness: Research for Ask NH Education Facts

Cited facts and figures for answering Holderness, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Holderness's students attend Holderness Central School (kindergarten to grade 8) in the Holderness School District (SAU 48), then Plymouth Regional High School (grades 9–12) in the Pemi-Baker Regional School District (SAU 48), with the career programs at Plymouth Regional; the private Holderness School is in town and Plymouth State University is nearby.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `holderness-central-and-families.md` | Preschool at Holderness Central and Nearby; Child Care and Preschool Near Holderness; HCS School Day, Care, Calendar and Absences; HCS Buses, Storm Closings and Delays; How HCS Reaches Families; Registration, Guardianship, Counseling and Student Support at HCS; HCS Grade Sizes and Staff; Bullying and Conduct at HCS; Phones and Personal Devices at HCS | 17 | 84 | 4 | 25 MB |
| `holderness-curriculum-support-and-choices.md` | Reading, Math, Tests and Intervention at Holderness Central; Holderness Central's State Test Results Beside New Hampshire's and…; Algebra 1, Spanish, Enrichment, Technology and Robotics at…; Speech, Therapy, Aides and IEPs at Holderness Central; Holderness Central's 8th Graders and the Move to Plymouth Regional; Homeschooled and EFA Students at Holderness Central; Sports at Holderness Central; Holderness School and Education Freedom Account Providers in…; Holderness School and Holderness Central Events and Service | 10 | 52 | 3 | 5.6 MB |
| `money-and-governance.md` | The tax bill; Pemi-Baker's share; The $5.78 million budget; Buildings; Enrollment and governance | 15 | 55 | 7 | 7.8 MB |
| `plymouth-regional-from-holderness.md` | Getting From Holderness to Plymouth Regional High; Holderness Students at Plymouth Regional High: Size, the Move to 9th…; Career, Trades, Marine, Agriculture and Forestry Training Near…; How PRHS Students Do: Graduation, Test Results and Colleges; What PRHS's 2025 Survey Shows About 9th Graders' Connection,…; Levels of Play at PRHS; Teen Volunteer Programs at the Squam Lakes Natural Science Center | 7 | 34 | 6 | 7.9 MB |
| **Total** | | **49** | **225** | **20** | **46 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.14 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Holderness"`): 225 facts, 20 tables, 20 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 24 full, 2 with a written gap and no facts, 33 partial, 1 data only.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Holderness 148, town Holderness 33, district Pemi-Baker Regional 26, district Holderness School 7, (no place) 3, sau 48 2, district Winnisquam Regional 2, town Plymouth 1.
- **Pending facts:** 2 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 46 MB; each is under 100 MB.
- **Quotes:** 576 of 608 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Holderness Central promotes students in grades 7 and 8 who pass English, math, science and social studies and have accep… (`holderness-curriculum-support-and-choices.md` fact 2) | `raw/middle/hcs-handbook-2026-27.txt`: every figure in the fact found in the saved copy |
  | To register a child, including for kindergarten, Holderness Central asks families to call the main office (603-536-2538)… (`holderness-central-and-families.md` fact 1) | `raw/elementary/hcs-handbook-2026-27.txt`: every figure in the fact found in the saved copy |
  | SAU 48's Homeschooling page offers one document, a form that tells parents New Hampshire's HB 1268 requires notice when… (`holderness-curriculum-support-and-choices.md` fact 4) | `raw/middle/sau48-homeschooling.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 25 facts have every figure there; 17 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 68 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| A lakefront bill with an "$8.65 rate" (P2.1) | Out of date. $8.65 was the 2024 total rate; the 2025 rate (set November 4, 2025) is $9.42, and the 2026 rate was not set by November 18, 2026. Of the $9.42, the town takes $2.15, Grafton… |
| A Holderness Central budget "around $5.78 million" for "about 156 kids" (P2.2) | The dollars are right: the 2026 warrant's operating article is $5,782,908 (with $386,821 in special articles, total appropriations $6,169,729). The 156 is the 2024-25 count; the principal… |
| Spending per kid against Moultonborough or Meredith (P2.3) | FY2025 cost per pupil was $30,093 in Holderness (K-8) against $33,293 at Moultonborough's elementary level and $33,390 at Inter-Lakes', which serves Meredith (about 10% lower,… |
| The budget keeps creeping up while enrollment at Holderness Central is "flat or shrinking" (P8.1) | Partly. Enrollment at the school itself has been flat (143 to 162 since 2015-16; 156 in 2024-25; 167 to 168 in fall 2026), while Holderness's resident students of all grades fell from 244… |
| "How does the town calculate what we owe" Plymouth Regional High School (P8.2) | The town doesn't: the Pemi-Baker Regional School District sets an assessment and divides it among seven towns, half by students (average daily membership) and half by equalized property… |
| A local tax cap on the school budget (P8.3) | No local cap is in place. The statewide Question 2 failed in Holderness (459 yes, 711 no; 39.2%; 60% needed), as it did in Pemi-Baker (51.6%) and SAU 48 (51.2%), and neither the 2026… |
| Taxes on a $400,000 to $500,000 house away from the lake (P13.3) | No sample bill is worked out (the site's rates are the Ask's source). What explains the bill locally: assessments were at 71.31% of market in 2025, the town updated values in 2023 (homes… |
| A "roof or boiler bond at Town Meeting" (P16.2) | No bond. The boilers were replaced in 2025 for $458,384 from the building reserve with no tax money; roof work (2025) and a kitchen roof and well (2026, $93,761) also came from reserve;… |
| "Most of the houses are seasonal" (P13.1) | Not most. The site's ACS 2020-2024 estimate is 576 seasonal homes of 1,514 housing units (38.0%, **derived**; margin of error on the 576 is 136), down from 751 of 1,591 (47.2%) in… |
| Closing or consolidating grades (P20.3) | No study, vote or discussion was found. The school's enrollment has been 150 to 159 in 2025-26 and 162 to 168 since August 2026; closing a school now takes a majority vote in every town… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **town/Plymouth/money-and-governance.md:** its Not retrieved item "Holderness School District's 2026 warrant (whether it held an open enrollment vote)" is answered: Article 02 of the March 11, 2026 warrant proposed open enrollment for at most one non-resident student (district-attendance-zones-and-transfers fact 1 here); the result is not posted. Its district-tax-and-state-aid fact 2 (Holderness 19.7765%, about…
- **town/Thornton/money-and-governance.md:** the SAU 48 job openings page it reads (district-classrooms-and-staff fact 3) lists one Holderness opening; this file's district-classrooms-and-staff fact 1 gives the Holderness side.
- **town/Moultonborough/money-and-governance.md and town/Meredith/money-and-governance.md:** Holderness's property value per student ($6.5 million) and its elementary cost per pupil ($30,093) can be set beside theirs (tables holderness_property_value_per_student_fy2026 and holderness_neighbors_cost_per_pupil_fy2025). Nothing contradicts them.

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: drive.google.com (3), nhnature.org (3), hcs.pemibaker.org (3), www.holderness-nh.gov (2), api.census.gov (2), www.fdmealplanner.com (1), ireport.education.nh.gov (1), prhsbobcats.arbiterwebsites.com (1). 

**Browser pass, November 29, 2026 (Chrome):** the four Squam Lakes Natural Science Center pages and its volunteer and employment pages opened and matched the WebFetch notes (added the full school rate sheet, district-pe-outdoor-and-athletics 11, and browser-pass notes on town-child-care 5, district-pe-outdoor-and-athletics 6 and 7 and the teen volunteer fact); the FD MealPlanner menu app opened as a guest (added adult meal prices and the vendor contact, district-meals 10); NH Employment Security's community profile added commuting and employers (town-community-profile 2). Not readable: the Tutor.com Drive file (does not exist), the town's November 3 election results attachment (an image-only PDF), the school's iReport page (never finished loading), PRHS's team pages (no text posted), FinalForms (login). Details are in each file's "Not retrieved" bullets.
