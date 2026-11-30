# Alexandria: Research for Ask NH Education Facts

Cited facts and figures for answering Alexandria, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Alexandria has no school of its own. Its students attend Newfound Elementary School at Bristol (kindergarten to grade 4), Newfound Memorial Middle School (grades 5–8) and Newfound Regional High School (grades 9–12) in the Newfound Area School District (SAU 4), which is now four towns (Alexandria, Bristol, Danbury and New Hampton) after Bridgewater, Hebron and Groton left, with the Huot Center in Laconia and Plymouth State University nearby.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `bristol-elementary-from-alexandria.md` | Bus Rides From Alexandria, New Stops and Closing Decisions; Alexandria's Roads, Plowing and Weight Limits Where School Buses Run; Drop-Off and Pick-Up Times, Care, Emergency Pickups and Remote Days; Preschool for Children From Alexandria; Child Care and Head Start Near Alexandria; Class Sizes at the Bristol School Compared; Chromebooks, Screens and Phones in the Elementary Grades; Portal, Grades and Snow Alerts on a Phone; Cell and Internet Service in Alexandria | 13 | 58 | 4 | 16 MB |
| `money-and-governance.md` | The 2026 revaluation matters more than the split.; The split's first-year effect on Alexandria was small and the sources don't isolate it.; Late tax bills pre-date the split.; Pasquaney tuition is a formula, not a fixed sum.; No district school in Alexandria since about 2008.; Newfound uses SB2. | 11 | 60 | 5 | 17 MB |
| `newfound-high-and-huot-from-alexandria.md` | Plans After Graduation, Math Beyond Calculus, Online Credit and…; Counselors, Moving Up From Middle School and College Planning Help; Vaping, Tobacco and Bullying at Newfound Regional High; Tardy and Truancy Rules at Newfound Regional High; NHIAA Rules on Playing for an Outside Team; Newfound's Rule on Outside Teams and Rides Home; Electrical, Welding, FFA and the Spring Look at Huot and Winnisquam; Road Distances From Alexandria to Huot, Winnisquam and NRHS; Agriculture, Forestry and Outdoor Courses at Newfound… | 16 | 37 | 4 | 2.0 MB |
| `newfound-middle-support-and-choices-from-alexandria.md` | Arrival, Before-School Care and After-School Help at NMMS; Bus 717 From Alexandria to NMMS, and No Late Bus; NMMS Practice Times; Costs Families May Pay at NMMS; What Breakfast and Lunch Cost at NMMS; IEP Meetings and Who Coordinates 504 Plans; Aides and Speech Staff at Bristol Elementary, and When Grade 5 Moves…; The Move to NMMS and the Move to High School; Alexandria Homeschoolers and Newfound Sports, Band and Paperwork | 13 | 39 | 3 | 7.0 MB |
| **Total** | | **53** | **194** | **16** | **42 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.12 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Alexandria"`): 194 facts, 16 tables, 16 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 33 full, 26 partial, 1 data only.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Newfound Area 128, town Alexandria 46, district Pasquaney 4, (no place) 3, sau 4 1, town Laconia 1, town Plymouth 1.
- **Pending facts:** 1 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 42 MB; each is under 100 MB.
- **Quotes:** 462 of 469 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | The Bristol school's 2026-27 staff list has two school counselors and a school psychologist, a social worker is shared a… (`bristol-elementary-from-alexandria.md` fact 5) | `raw/elementary/docs/newfound-elementary-handbook-2026-27.txt`: every figure in the fact found in the saved copy |
  | Newfound's Technology Plan (revised November 14, 2025) says the district "has achieved a full 1:1 Chromebook program" wi… (`bristol-elementary-from-alexandria.md` fact 1) | `raw/elementary/docs/nasd-technology-plan-2025-2027.txt`: every figure in the fact found in the saved copy |
  | The Bristol school's Volunteer Protocol page tells a would-be designated volunteer to make a fingerprint appointment wit… (`bristol-elementary-from-alexandria.md` fact 1) | `raw/elementary/pages/bes-volunteer-protocol.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 13 facts have every figure there; 12 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 50 derived facts were skipped.
- **Done in review:** the algebra course lengths in `newfound-high-and-huot-from-alexandria.md` were corrected to the catalog's (see New Hampton's README).

## Premises checked

| Question says | What the sources show |
|---|---|
| The bus picks up very early near Mount Cardigan (P1.1) | Yes. On the 2026-27 sheets route 717 makes its first pick-up on Mount Cardigan Road at 6:43 a.m. and reaches the Bristol school at 7:27 (44 minutes, derived), 33 minutes before the 8:00… |
| Care in Bristol "lines up with the elementary bell schedule" (P1.2) | After school, yes: Project Promise runs from 2:35 and the Tapply-Thompson program until 5:30 p.m. Before school, no care was found, and no source says how a child gets home from either… |
| The district may offer regular pre-K for 4-year-olds (P1.3) | No. The district's preschool is a special education program at New Hampton that takes other children only "to fill the classroom" (Bristol's district-preschool 2); the Alexandria Town… |
| A remote snow day with a home internet outage could mean an absence (P8.3) | For kindergarten to grade 4 the work is a paper "blizzard bag," the school says it isn't using computers on those days, and a child who doesn't finish or make a significant attempt is… |
| Mud season in March and April makes dirt roads unsafe for buses (P9.3) | Not confirmed or refuted. About 63% of Alexandria's Class V road miles are gravel (derived), but no mud-season rule, spring posting list or bus rule for road conditions was found; the… |
| The town plows may not have cleared the back roads by 6:30 a.m. (P12.2) | The town's snow policy puts school bus routes first and says each plow route should be cleared "within one hour of the bus route time," and says the superintendent or a representative will… |
| SAU 4 has someone to call for a new bus stop (P15.3) | No one with a transportation title is listed. Policy EEA makes the Superintendent or a designee the Transportation Coordinator, requests go to that coordinator in writing, and the bus… |
| A retired teacher can volunteer to read with children (P18.3) | Volunteering is open and reading aloud is listed, but anyone with regular contact must be approved and background-checked; no exemption for teachers was found, and the Bristol school's… |
| A neighbor in Alexandria can go on the emergency pickup list (P19.2) | Yes, if the parent names the person in writing: policy JEDB releases a student to a "written designee of the parent or legal guardian"; the school keeps a relative's or friend's number for… |
| A portal or app shows grades, attendance and snow alerts (P19.3) | Yes: the Infinite Campus Parent Portal and Campus Parent app, with notification settings and phone, text or email alerts; but cell coverage in Alexandria is limited, and the elementary… |
| Class sizes here compare with bigger districts down south (P8.1) | Newfound's 2026 averages (13.0 and 16.5) are below the six larger New Hampshire districts' (17.5 to 21.0); no Massachusetts figures are in the sources (district-classrooms-and-staff 1-2). |
| Alexandria's school taxes are going up because Bridgewater, Hebron and Groton left (P2.1) | Partly. In 2025, the first tax year after the split, Alexandria's local education tax rose 2.6% and its local education rate 1.5% (derived), and the Select Board said in October 2025 that… |
| Only about 1,000 kids, yet the SAU 4 budget climbs (P2.2) | The size is right: 1,003 students in February 2026 (997 on the first day of 2026-27; 1,024 in September 2025). SAU 4 has no separate assessment: its central office is the "All Other… |
| A tax cap that voters override every spring (P2.3) | Not as described. The cap is Newfound's own 2% local cap (adopted March 13, 2012). What returns each spring is petitions to rescind or raise it, and all failed (2025: 491 to 866 and 469 to… |
| Lakefront owners pay a lot of school tax though half the houses on the road have no children (P3.2) | School tax follows assessed value, not children: the town bills Newfound's school tax with the town, county and state education tax on property value. The 2026 revaluation puts a base… |
| Alexandria may not have its own elementary school (P10.1) | Right. The Alexandria Village School closed as a district school after 2007 (federal data); the Town owns the building. Families in Alexandria, Bristol and Danbury register kindergartners… |
| Alexandria's tax bill will be higher than Bridgewater's or Hebron's because of the split (P10.2) | Higher, but not because of the split. In 2024, before it, Alexandria's full value rate was $12.49 against $5.20 (Bridgewater) and $4.41 (Hebron); in 2025 it was $12.10 against $5.12 and… |
| Talk of closing or consolidating more schools (P10.3) | One school has closed (Danbury Elementary, before 2026-27) and the board declared its building unused on October 5, 2026. Spending on the consolidation plan stopped on August 10, 2026… |
| Work permits at 15 (P13.2) | A youth under 16 needs a Youth Employment Certificate, which the NH Department of Labor's packet (linked by SAU 4) says covers ages 12 to 15; a 16- or 17-year-old needs a parent's written… |
| Tax bills were badly delayed after the district split (P13.3) | Delayed, but before the split: the 2024 rates for all seven member towns were set December 17 to 20, 2024. Alexandria's 2025 rate was set December 16, 2025, and 59 of 237 towns statewide… |
| The new Pasquaney district is paying tuition for its middle and high school students (P16.1) | Yes, by a reciprocal three-year formula agreement (July 1, 2025 to June 30, 2028), not a fixed sum, and with no minimum number of students. Pasquaney students may also choose Plymouth for… |
| No school in Alexandria anymore (P18.1) | The reason and the year of the vote were not found. The federal data and the town reports show a very small school that the district closed after 2007; some residents tried to keep it open. |
| SB2 school voting (P18.2) | Newfound's own documents call its meeting "SB2". In 2026 the session added $1,444,495 to the operating budget and the ballot then rejected it, so the default budget applied. |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Bristol's file (town/Bristol/money-and-governance.md):** nothing contradicts it. It adds that the district's business administrator is now Michael Limanni (SAU 4 Business Office page, November 29, 2026), that the school board's next regular meeting is December 14, 2026 at 6:30 pm, and that the October 5, 2026 vote declared the Danbury building unused (district-consolidation-history 3).
- **Campton's file (town/Campton/money-and-governance.md, district-tax-and-state-aid 9):** Campton's selectmen were told the state "released their formula late" for 2025, which fits the statewide count of 59 of 237 towns setting 2025 rates in December or later (property-tax-bills-and-escrow 4 here); Alexandria's 2024 rate was late too (December 18, 2024), before that formula issue.
- **Bristol `newfound-high-and-huot.md`:** (1) Another list of NRHS's AP subjects: the 2026-27 handbook, "The Advanced Placement Program (AP)," lists Biology, Calculus, Computer Science, English, French, Macroeconomics, Microeconomics, Studio Art, Spanish, Statistics and U.S. History, which adds Macroeconomics, Microeconomics and Spanish to the three lists Bristol's discrepancy note names…
- **Tilton `high-school-and-wicc.md`:** its table winnisquam_wicc_programs_2026_27 names FFA for two Winnisquam Career Center programs; NH FFA's chapter page lists a Winnisquam chapter at the Winnisquam Regional Agricultural Center in Tilton and no Newfound chapter (cte-center-programs 3 here).

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.laconiadailysun.com (4), sites.google.com (3), www.education.nh.gov (2), www.facebook.com (2), revenue.nh.gov (2), www.nhes.nh.gov (2), www.sau4.org (1), www.bhvsnh.org (1), www.sau108.org (1), api.census.gov (1), vlacs.my.site.com (1), vlacs.org (1), nrhs.sau4.org (1), www.nhffa.org (1). 

**Browser pass, November 29, 2026 (Chrome):** read four Laconia Daily Sun articles (the cause of the late 2024 tax rates, now property-tax-bills-and-escrow 6 and 7, and Newfound's return to in-house food service, district-meals 6), NH DOE's Home Education page (district-homeschool-access 5), its Farm to School page and the NH Harvest of the Month pages (district-meals 5), Newfound's Canva fact sheet and Google Slides summary of cuts (district-tax-and-state-aid 14, district-budget-and-cost 3; the cuts summary is kept once, in New Hampton's money-and-governance.md), the NMMS winter registration page (district-pe-outdoor-and-athletics 2), the Midstep brochure (kept once, in New Hampton's new-hampton-curriculum-support-and-newfound-middle.md school-programs-after-grade-6 3), NH Employment Security's community profile (town-community-profile 1) and Pasquaney's 2026 board minutes (district-tuition-contracts 9). Corrected: fact 5 and the Summary no longer say no source gives the cause of the late rates. Not readable: the DRA's 2026 rate PDF and the other DRA PDFs (Access Denied; Chrome's viewer can't be read), the NHES profile PDF, the Winnisquam site (Google sign-in), Facebook, the VLACS portal. Details are in each file's "Not retrieved" bullets.
