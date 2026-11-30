# Greenville: Research for Ask NH Education Facts

Cited facts and figures for answering Greenville, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Greenville's students attend Highbridge Hill Elementary (preschool to grade 4) in New Ipswich, Boynton Middle School (grades 5–8) and Mascenic Regional High School (grades 9–12), in the Mascenic Regional School District (SAU 87, with New Ipswich), with career programs through the Region 14 center at ConVal High. Greenville's own elementary school building on Adams Street is closed.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `boynton-support-and-choices-from-greenville.md` | English Learners, Counseling and Parent Permission for Greenville…; ESOL Staffing and Boynton's Paraprofessionals; Who to Call About IEPs and 504 Plans, Parent Rights, and Placements…; IEP Meetings, Notices and Parent Consent: What Teachers Must Be Told; Reading Instruction, Retention Rules and State Testing for New…; Which Grades and Subjects States Test: Massachusetts's MCAS Compared; Report Cards, Grades and Parent Concerns at Boynton; Late Buses, Practice Rides and Away-Game Buses for Boynton and…; Boynton… | 13 | 52 | 2 | 26 MB |
| `highbridge-hill-and-families-from-greenville.md` | 16 fact topics, 52 facts and 3 number tables.; Written from the New Ipswich side's files, not repeated.; Bus sheets. | 16 | 53 | 3 | 13 MB |
| `mascenic-high-and-region-14-from-greenville.md` | Region 14 and Mascenic's Career and Technical Programs, From…; Road Distances From Greenville to Mascenic, ConVal and Milford; Graduation Credits, Courses and the Move to Mascenic High; Computing and Engineering Courses at Mascenic; Bullying, Vaping and Attendance at Mascenic High; FAFSA Help for Mascenic Seniors; Employers Hiring Mascenic and Region 14 Students; Federal Limits on Teenagers in Carpentry and Remodeling Work; A Community College Automotive Degree and the ASE Tests | 12 | 42 | 1 | 6.9 MB |
| `money-and-governance.md` | Greenville's school tax rate has fallen, not risen, since 2022 (but the district is asking for more).; The old Greenville Elementary building is the SAU 87 central office and Greenville's district polling place.; Seats and shares; Tuition and buses are not in the "SAU budget".; Teacher pay; Hiring and subs | 12 | 58 | 4 | 22 MB |
| **Total** | | **53** | **205** | **10** | **68 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.1 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Greenville"`): 205 facts, 10 tables, 10 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 39 partial, 21 full.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Mascenic Regional 156, (no place) 24, town Greenville 15, sau 87 2, district Contoocook Valley 1.
- **Pending facts:** 10 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 68 MB; each is under 100 MB.
- **Quotes:** 469 of 497 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | To apply for CAPHR Head Start, families call (603) 668-8010 ext. 6098, email headstart@caphr.org or use the online appli… (`highbridge-hill-and-families-from-greenville.md` fact 3) | `raw/elementary/caphr-head-start-page.txt`: every figure in the fact found in the saved copy |
  | Mascenic's FY28 draft 1 budget (November 2, 2026) proposes $34,100 for Boynton athletic transportation, noting "62 away… (`boynton-support-and-choices-from-greenville.md` fact 4) | `raw/middle/board/mascenic-fy28-budget-v1-all-accounts-2026-11-02.txt`: every figure in the fact found in the saved copy |
  | Healthy Kids says on its website that it accepts state child care assistance and Child Care Aware at many locations, tak… (`highbridge-hill-and-families-from-greenville.md` fact 2) | `raw/elementary/healthykids-how-to-save-page.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 27 facts have every figure there; 8 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 50 derived facts were skipped.
- **Done in review:** New Ipswich's files now note Greenville's finding of two Greenville and three New Ipswich board seats and the ASVAB content in Mascenic's Senior Math course. Open: the handbook says Title I serves both the elementary and middle school, while this file's Boynton agent found a source that says Boynton has none; not resolved.

## Premises checked

| Question says | What the sources show |
|---|---|
| The preschool is public, or only for children with special needs (P1.1) | Both are partly wrong. It is public and not limited to children with disabilities (federal law requires mixed groups), but in 2026-27 it is for 4-year-olds only, was approaching capacity… |
| A morning bus ride "from downtown Greenville over to New Ipswich" (P1.2) | Highbridge Hill is 2.3 road miles from the Greenville Town Hall (derived). Downtown Greenville stops are picked up between 8:25 and 8:40 a.m., so a ride is about 8 to 20 minutes if buses… |
| Before-school care is available for a 7:30 shift in Nashua (P1.3) | Healthy Kids drop-off starts at 6:30 a.m. at the school. Nashua City Hall is about 50 minutes from the Greenville Town Hall (derived), so the hours can work for a 7:30 start; rates were… |
| Notices and report cards can be had in Spanish (P3.2) | Not confirmed. Board policy says "reasonable efforts" will be made to communicate in a parent's primary language, and the meal policy promises meal information in a language parents… |
| An early release and a two-hour delay (P5.1) | Delays are real (school and buses start two hours later). Early release in the policy is an emergency weather release; the 2026-27 calendar has one half day (December 23), and Boynton… |
| Free or reduced lunch might be "automatic" or need a form every fall (P5.2) | Not automatic for every family. Mascenic says it enrolls children it finds categorically eligible, but not how; otherwise one household application covers all children and, under federal… |
| Back roads near the Mason line are served on snow mornings (P8.3) | No on-time or road-by-road data was found. The decision process and the two-hour delay rule are documented; two stops labeled Route 31 or Mason Road are on the listing… |
| Early intervention and speech screening "around here" (P11.2) | Greenville is in Region 5 of NH Birth to Three, served by Rise for baby and family in Keene through Monadnock Developmental Services; at age 3 the district takes over (fcess-early-supports… |
| Daycare and Head Start "right in Greenville" (P11.3) | None is listed in Greenville. The nearest Head Start is CAPHR's Milford site, 11.2 road miles and about 25 minutes away (derived) (town-child-care 1–3). |
| A school Chromebook comes home (P13.1) | No source says Highbridge Hill Chromebooks go home. The district manages its Chromebooks centrally, and Google says parents can't add Family Link controls on a school-managed Chromebook… |
| The district uses ParentSquare (P13.2) | Not found. Its tools are Thrillshare calls and texts, email blasts, PowerSchool, Pick Up Patrol, its website and Facebook page (district-family-communication 5–6). |
| A bus passes before 7:00 a.m. (P13.3) | A Highbridge Hill bus doesn't: the first Highbridge Hill pick-up is 7:58 a.m. Pick-ups before 7:00 are on the Mascenic High and Boynton run (district-transportation 6). |
| Recess and art, or "all test prep" (P17.1) | 30 minutes of recess every regular day and a 50-minute Unified Arts block daily; no block is labeled test preparation. How often a class has art isn't stated… |
| "A million background-check hoops" (P17.3) | Only "designated" volunteers (daily, regular or one-on-one contact) need a fingerprint check; all visitors sign in and wear a badge (district-volunteers-and-partners 1–4). |
| Two buses for two homes (P20.1) | Policy EEA says the district's duty ends at the attendance area and district line, both of which cover Greenville and New Ipswich, and sends such families to the superintendent's office; a… |
| Both parents get every message (P20.2) | Not guaranteed by what is posted: Thrillshare goes to one primary number, and the district was rebuilding how PowerSchool holds parent contacts in November 2026… |
| The school part of the Greenville bill "keeps going up" (P4.1) | Not in the last two tax years: Greenville's local school rate fell from $7.90 (2023) to $7.61 (2024) and $7.31 (2025), and the dollars raised for local schools fell from $1,788,663 to… |
| District enrollment "looks smaller than it used to be" (P4.1) | Mixed. The district's own count (with preschool) was 872 in October 2020, 890 in October 2025 and 833 in October 2026 (New Ipswich file, town-community-profile 4–5); Greenville's resident… |
| The old Greenville Elementary building is on Adams Street (P4.3) | Right: the 2025 and 2026 warrants say "SAU Building, 16 Adams St, Greenville"; a fire protection quote lists "Greenville Elementary School, 16 Adams St". The district's mailing address for… |
| "Voting is over" at the building (P4.3) | Voting there is for the district's March ballot (8 a.m. to 7 p.m.); the rest of the year it is the SAU central office (district-facilities-and-capital 1, 3). |
| The board asks employers before setting the budget (P10.3) | Not found. The district's published budget steps list staff, principals, the board, the Advisory Budget Committee and the SAU; no employer or business step appears… |
| An elementary school might reopen in Greenville (P11.1) | No proposal found. The SAU office occupies the building, and a 2026 study of closing "a school or the SAU office" failed; the architect told the district its buildings are over half full… |
| "Greenville's school ratings" look low on sites like Niche (P14.2) | Greenville has no school; its students attend Mascenic's three. GreatSchools rates them 7/10 (Highbridge Hill), 5/10 (Boynton) and 4/10 (Mascenic High); Niche refused automated requests… |
| A deliberative session this winter (P14.3) | Right: Wednesday, February 3, 2027, 6 p.m., Mascenic Regional High School auditorium in New Ipswich (snow date February 4); ballot voting March 9, 2027 (New Ipswich file,… |
| Teachers "seem to leave for higher-paying districts nearby" (P18.1) | Mixed. Mascenic's average salary in 2025-26 ($63,536) is below ConVal's ($68,879) and above Wilton-Lyndeborough's ($61,444) (site data). The district says its trouble is Massachusetts pay… |
| The "SAU #87 budget" holds special education tuition and bus contracts (P18.2) | No. The SAU office's own budget is $1,447,791.90 in Draft 1; tuition and bus lines sit in the school cost centers (district-sau-governance 5–6; district-budget-and-cost 3–6). |
| A license may be needed to sub (P19.1) | Not at the district: policy GCGA and the posting set pay by diploma or degree, with a background check; state rules let a non-credentialed substitute work up to 20 consecutive days… |
| The district helps with "emergency certification" (P19.2) | NH's educator rules have no credential by that name. The district hires on a Statement of Eligibility (15 teachers on site-based plans), and the rules allow a one-time In Process of… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Earlier files (town/New Ipswich/highbridge-hill-and-families.md):** (a) district-school-day-and-calendar 4 says Healthy Kids' flyer says "tuition assistance accepted"; the site's child care data lists the Highbridge Hill program as not accepting the NH Child Care Scholarship, so the two should be read together (district-school-day-and-calendar 2 here). (b) district-family-communication 2 says Highbridge Hill…
- **New Ipswich file (`town/New Ipswich/money-and-governance.md`):** (1) its district-sau-governance 7 says how many board seats belong to each town "was not found in a primary source"; the handbook's September 2026 directory lists two Greenville and three New Ipswich members (district-sau-governance 1 here). (2) The highlights sheet for FY28 Draft 1 in `town/New…
- **Wilton's `money-and-governance.md`, district-budget-and-cost 12:** its Wilton-Lyndeborough average salary ($61,444) matches the site's; Mascenic's 2025-26 average is $63,536 (this file's district-budget-and-cost 10).

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.greenvillenh.org (3), www.mascenic.org (2), scholars.unh.edu (2), app.eduportal.com (1), www.arbiterlive.com (1), mascenicathletics.bigteams.com (1), www.healthykidsprograms.com (1), www.dhhs.nh.gov (1), www.fitchburgstate.edu (1), www.revenue.nh.gov (1), www.niche.com (1). Not yet opened in a browser.
