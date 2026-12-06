# Grafton: Research for Ask NH Education Facts

Cited facts and figures for answering Grafton, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Grafton has no school of its own. It is one of five towns (Canaan, Dorchester, Enfield, Grafton and Orange) in the Mascoma Valley Regional School District, a single cooperative district that is all of SAU 62 and has its office in Enfield. The district runs Canaan Elementary School and Enfield Village School (preschool to grade 4), Indian River School (grades 5-8) and Mascoma Valley Regional High School (grades 9-12), the last two side by side on Royal Road in Canaan, and sends juniors and seniors to the Hartford Area Career and Technology Center in Vermont. Grafton children go to Canaan Elementary, except those on the Route 4A side of town, who go to Enfield Village School.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `grafton-elementary-and-families.md` | Which Elementary School a Grafton Address Is Assigned To, and Asking…; Kindergarten Day Length by District; Kindergarten Entry Age Cutoff by District; Kindergarten Registration by District; Public Preschool Programs by District; Child Care and Preschool Near a Town; Recreation, After-School and Summer Programs; School Buses, Routes and Storm Closings; Roads, Sidewalks and Safe Routes Near Schools | 17 | 45 | 2 | 19 MB |
| `grafton-indian-river-and-support.md` | Canaan Elementary, Enfield Village and Indian River Against Lebanon,…; Indian River School's Teachers: Experience, Absences and New Hires; Special Education Referrals, 504 Plans and Out-of-District…; Reading Screening, Retention After Grade 3 and Help at Indian River; Algebra I in Grade 8 and Starting It in Grade 9; Alma, Not PowerSchool, and Who to Email at Indian River; Remote Learning Days in Bad Weather; Devices and Internet for Remote Learning; Home Internet in Grafton for Remote and Online Schoolwork | 15 | 34 | 6 | 1.0 MB |
| `grafton-mascoma-high-from-grafton.md` | The Hartford Career Center for Grafton Students: Welding, Carpentry,…; Grafton's Bus Run to Mascoma High and the Missing Late Bus; What the District Pays for Sports at Mascoma High and What Families…; Sports Medicine and the Athletic Trainer at Mascoma High; Mascoma High's Attendance Rules: Family Days, Snow Mornings and…; Advanced Courses, Free College Courses and Online Classes at Mascoma…; How Many Freshmen and How Many Teachers at Mascoma High; Counselors, Getting Help When Overwhelmed and Transcripts at… | 12 | 50 | 5 | 21 MB |
| `money-and-governance.md` | Taxes; State aid; Cost split; Classroom, administration and buses; Voting; Question 2; Homeschool and EFA; Choices | 7 | 31 | 6 | 0.8 MB |
| **Total** | | **51** | **160** | **19** | **42 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.37 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Grafton"`): 160 facts, 19 tables, 19 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 32 partial, 28 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Mascoma Valley Regional 104, town Grafton 50, (no place) 4, town Canaan 2.
- **Pending facts:** 5 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 42 MB; each is under 100 MB.
- **Quotes:** 508 of 534 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Indian River School's band is a school-day class that any student in grades 5 to 8 may elect, its handbook says the band… (`grafton-indian-river-and-support.md` fact 1) | `raw/middle/irs/irs-handbook-2026-27.txt`: every figure in the fact found in the saved copy |
  | Indian River School's 2026-27 handbook tells families with a concern, such as homework, to start with the teacher, then… (`grafton-indian-river-and-support.md` fact 2) | `raw/middle/irs/irs-handbook-2026-27.txt`: every figure in the fact found in the saved copy |
  | The Royals Athletic Boosters say money raised by teams and the club can pay for team meals, summer league fees, equipmen… (`grafton-mascoma-high-from-grafton.md` fact 4) | `raw/high/royals-athletic-boosters-team-needs-cleaned.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 22 facts have every figure there; 5 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 66 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| Canaan Elementary has "full-day kindergarten and pre-K" (P1.1) | Pre-K is half-day at both elementary schools (Canaan Elementary 8:00 to 11:30 or 11:45 to 3:00, two days a week for 3-year-olds and three for 4-year-olds; Enfield Village 8:00 to 11:00 or… |
| "The Route 4 end of Grafton" rides "up to Canaan" (P1.2) | Two different roads. Route 4 (Main Street in Grafton) stops near Canaan are on Grafton's own run M-7/9: 2 to 11 minutes to Canaan Elementary in the morning (derived), but the far east end… |
| A kindergarten cutoff date (P1.3) | Five on or before September 30 (enrollment page and handbooks); policy JEB says "before September 30," so the wording differs for a child born on exactly September 30. Registration for… |
| After-school programs "in Canaan or Enfield" (P2.3) | Yes, but no current hours, fees or openings are posted: the Canaan Afterschool Program (a 2022-23 flyer) and the Enfield Village After School Program (licensed for 60; a 2017-18 brochure).… |
| Free breakfast and lunch for all, or yearly paperwork (P6.1) | Not free for all: at both elementary schools full price is $1.75 for breakfast and $3.00 for lunch; reduced price is $0 and $0.40; a new application is needed each year unless the school… |
| A text before a two-hour delay (P6.2) | Alerts are described as an email or voice message through the district's alert system, the website and the media; no source mentions text messages and none gives a time. Grafton's first… |
| Who to call for supplies or winter gear (P6.3) | No school program for supplies or coats was found. The district names a Title I Family Liaison and a social worker; Grafton's Welfare Department (by appointment, 603-523-7140) and Friends… |
| Enough speech and occupational therapists (P8.1) | Both elementary schools list a speech-language pathologist or assistant and an occupational therapist (the same person at both), though Enfield Village's 2026-27 handbook shows its… |
| A dirt road off "Slab City" with a mud or ice pickup (P9.1) | Slab City is in Grafton and on Grafton's own run (stops on Slab City Road itself and at its junctions with Joyce Drive, Barney Hill Road and Dean Hill Road). Policy EEAC lets the… |
| "Canaan or Enfield" for a house off Grafton Pond Road (P12.1) | Grafton Pond Road lies partly in Grafton and partly in Enfield (Enfield's research put its corner with Oakhill Road in Enfield), and its stops are on Enfield Village's Route M1, not on… |
| Enfield Village instead of Canaan for a house near the Orange line (P18.1) | The Route 4A side is Grafton's southwest corner; Orange adjoins Grafton's north and northeast, so a house near the Orange line is in the Canaan Elementary area. State law lets a parent ask… |
| A full-time nurse every day (P18.2) | Canaan Elementary's staff list and handbook and Enfield Village's handbook each list a nurse, and the budget has a nurse salary line for each school; no source gives hours. State law… |
| Calendar and early release days (P18.3) | 2026-27: six early dismissals (Canaan's file). Policy IC has the board approve the next calendar by March 1; the district's and school's calendar pages carry it. |
| Retirees volunteering, background check first (P19.3) | Yes to volunteering with an application; a background check is required for "designated volunteers," and the principal decides which positions are designated; others work only under a… |
| Bus time to Indian River and drop-off in Grafton (P20.1) | Same bus as the elementary run: first pickup 6:50 a.m., Indian River at 7:55; leaves Indian River 3:05 p.m., Grafton drop-offs 3:19 to 4:13 p.m. (table). |
| Slab City, Kilton Pond, Isinglass Mountain in Grafton; Grafton Pond Road (Brief) | Slab City Road, Kilton Pond and Isinglass Mountain (peak and Ruggles Mine) are inside Grafton in OpenStreetMap; the town's own report and Grafton's M-7/9 run name Slab City Road and Dean… |
| Mascoma students can take welding, carpentry or auto tech at "Hartford Tech," and the bus goes (P3.1) | **Yes.** HACTC teaches Industrial Mechanics and Welding, Building Trades (the carpentry-type program, where students build a house) and Automotive Technology, all open to Mascoma juniors… |
| "Every meeting is about college prep" (P3.3) | **Can't be checked.** No source records what families hear at meetings. The published facts: 24% of juniors and seniors attended HACTC in 2024-25, the Class of 2024's plans were 36%… |
| Mascoma has enough AP, advanced math and computer science for a competitive engineering school (P5.1) | **Partly shown.** Mascoma lists nine AP courses, a path to AP Calculus by grade 12 and two AP computer science courses, but no AP Physics and no engineering course in the building (the two… |
| Dual enrollment is free at Mascoma (P9.2) | **Mostly.** Up to two community college courses a year are tuition-free, subject to funding, for students in grades 10–12, if the district has an approved policy and an agreement with the… |
| There is (or isn't) a late activity bus to Grafton (P15.2) | **None found.** Grafton's own run, M-7/9, and Enfield's Route M1, which also serves the Route 4A side of Grafton, both leave the high school at 3:05 p.m. and have no later run; the school… |
| An athletic trainer on the sidelines (P15.3) | **Not shown.** The handbook's consent form mentions "an athletic trainer if needed," but no source names one on staff; the superintendent's 2027-28 proposal adds the first athletic trainer… |
| How many counselors (P16.1) | **Three, or five, depending on the source.** The 2026-27 handbook lists three school counselors, a social worker and a nurse; the federal 2023-24 data count 5.0 full-time-equivalent… |
| Grafton had 20 resident 9th graders in 2025-26 (P16.3) | **Matches the site's count** (20, against 5 in 10th grade, 9 in 11th and 11 in 12th; 9 residents were in 8th grade that year). The whole 9th grade was 76 students on October 1, 2026… |
| Mascoma has "way fewer kids than twenty years ago" (P4.1) | Correct for the district: 1,466 students on October 1, 2006 and 989 on October 1, 2026 (down 32.5%, **derived**). Grafton's own count moved less: 148 (the site's 2014 row) to 132 (the 2026… |
| The school tax bill goes up every year (P4.1) | Partly. The local school tax Grafton raised rose in 9 of 11 yearly changes from 2014 to 2025 (down in 2016 and 2023), but Grafton's posted rate fell by about half in 2025 after a… |
| Grafton votes at the Grafton Fire & Ambulance Station (P4.3) | Correct. The district's 2026 warrant lists that station, 8 a.m. to 7 p.m.; the town's pages put the fire and ambulance station at 5 Library Road. |
| A vote "down" matters (P4.3) | The vote is a district-wide total of all five towns' ballots, so Grafton alone can't defeat or pass the budget (Grafton cast 314 of 1,929 ballots in 2026). A defeated budget is replaced by… |
| A "yearly homeschool notification or evaluation" (P7.3) | Out of date. Since July 1, 2026 state law requires no yearly record or evaluation for home education, and Mascoma's own policy (IHBG) said even before then that no annual notice was… |
| Grafton may pay more per kid than Enfield (P14.1) | Not in 2025: $30,705 against $30,697 per resident student. In 2024, 4.5% more ($29,600 against $28,315). After state aid, Grafton's local school tax per student was lower ($21,772 against… |
| "If New Hampshire passes" a school tax cap (P14.2) | Out of date. Question 2 was on the November 3, 2026 ballot. Grafton voted 73.2% yes (unofficial), but the cap was decided across the five towns together (55.42%, 60% needed), so no cap… |
| A cost per student "around $27,000" (P14.3) | Correct as NH DOE's figure for 2024-25 ($27,044; state $22,699), a district average from a different method than Grafton's share per student ($30,705, which includes debt payments and… |
| A "ballot vote or an in-person town meeting" in March (P19.1) | A ballot vote. Both the district and the Town of Grafton use official ballot (SB2) voting: a January or February deliberative session to discuss and amend, then a ballot vote on the second… |
| "Most families" homeschool or pay for private school (P12.2) | Not supported. EFA students are about 15.5% of Grafton's counted resident students (**derived**), and the Census estimate (site data) puts private or home schooling at roughly a fifth of… |
| Private options "nearby" (P5.3) | Cardigan Mountain School in Canaan (a boys' school) is nearest at 25 minutes by road from the town offices; the others are 55 to 61 minutes. Ledyard Charter School (Lebanon, 43 minutes) is… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Grafton elementary agent (`grafton-elementary-and-families.md`):** the road distances and drive times in table grafton_distances_to_schools (Grafton Town Offices to Canaan Elementary 8.3 miles and 17 minutes, to Enfield Village School 15.3 miles and 30 minutes, to Indian River and the high school 13.0 miles and 26 minutes); the town's Highway Department keeps about 60 miles of road, 50 unpaved (Selectmen's…
- **Grafton Indian River and support agent (`grafton-indian-river-and-support.md`):** Mascoma's open enrollment vote (town-school-options-nearby fact 6) and policy JJJ for homeschooled and EFA students (district-homeschool-access fact 1) affect band and softball sign-up (P20.2).
- **Enfield's file (`town/Enfield/money-and-governance.md`), district-consolidation-history fact 1:** it says no study, petition or vote on a member town leaving the cooperative was found. Article 20 on Grafton's 2026 town warrant (this file, district-consolidation-history fact 1) was a petition asking the district's school board to review the feasibility of Grafton's withdrawal; its result and any review committee…
- **Canaan's file (`town/Canaan/money-and-governance.md`), tables mascoma_town_cost_shares_by_year and mascoma_town_cost_share_per_pupil_2025:** Grafton's rows reproduce exactly (this file's mascoma_town_cost_share_per_pupil_2024_2025), and Grafton's own DRA 2025 rate sheet confirms the $4,206,618 net cooperative school appropriation, so the method is verified for Grafton.
- **Library (`district-practices.md`, budget-form-and-vote-dates fact 83):** consistent with the 2027 deliberative session date; Grafton's polling place and the 2026 hours are in town-government-and-civic-spaces fact 1.

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.mascomaschools.org (4), www.nhes.nh.gov (3), irs.mascomaschools.org (3), www.townofgraftonnh.com (2), ellismusic.com (2), www.familyid.com (2), mvrhs.mascomaschools.org (2), ces.mascomaschools.org (1), evs.mascomaschools.org (1), scholars.unh.edu (1), nationalblueribbonschools.ed.gov (1), support.getalma.com (1), support.helloalma.com (1), www.nhiaa.org (1). Chrome pass, December 5, 2026 (one Sonnet agent for Grafton, Cornish, Unity and Rumney): 7 facts added. The Mascoma Budget Committee's November 23 minutes (the superintendent: a drop in state aid raises tax rates even at a flat budget); the draft default budget for 2027-28 ($32,027,677, not submitted); the SAU budget as its own warrant article for the first time (hearing December 7); the athletics registration portal's $0 winter-athletics listings; NH Employment Security's WIOA Adult page; and the Canaan Elementary and Enfield Village nurse pages and the Homeless & At Risk Families page. The November 30 vote result is not posted. The Mascoma Assessment Schedule PDF is a scanned image (2025-26) and was not read.
