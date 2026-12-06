# Salisbury: Research for Ask NH Education Facts

Cited facts and figures for answering Salisbury, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Salisbury's students attend Salisbury Elementary School in town (kindergarten to grade 5; the questions say around 60 children), then Merrimack Valley Middle School (grades 6–8) and Merrimack Valley High School (grades 9–12) in Penacook, all in the Merrimack Valley School District (SAU 46, with Boscawen, Loudon, Penacook (Concord) and Webster), with the Concord Regional Technical Center for career programs and the Merrimack Valley Learning Center for grades 6–12.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `merrimack-valley-high-from-salisbury.md` | The CRTC and Salisbury's Students; MVHS From Salisbury: Courses, Credit, the Learning Center and…; How UNH Reads Grades From Schools With Few Upper-Level Courses; A Summer Program for Talented Juniors; MVHS Absence Rules and Emergency Calls; Counselors, Failing Grades, Credit Recovery and College Help at MVHS; Where MVHS Graduates Go, and What Can't Be Said for Salisbury; Scholarships That Name Salisbury; Salisbury Explorers Post 74 and Volunteer Firefighting | 10 | 26 | 3 | 4.1 MB |
| `money-and-governance.md` | Salisbury's tax bill; Whether SES could close; Voice and votes; Memorial Field and choices; Seniors | 12 | 36 | 11 | 1.8 MB |
| `salisbury-buses-and-merrimack-valley-middle.md` | Salisbury's Bus Routes, Rides, Late Buses, Bus Changes and the Move…; Delay and Early-Release Calls, Who Gets Them, and Alma for Two…; Snow Days, Remote Learning Days and June Make-Up Days; Contracted Paraprofessional Costs, the Budget and One-on-One Aides; Counseling, Behavior Support and Welcome at Salisbury Elementary and…; From a School of 63 to a Middle School of 472: Salisbury's Fifth… | 6 | 33 | 3 | 2.7 MB |
| `salisbury-elementary-and-families.md` | Salisbury Elementary's Size, Classes, Grade Groups and Staff; Art, Music, the Fifth-Grade Band and the Modern Band at Salisbury…; Band and Chorus at Merrimack Valley Middle and High Schools; Special Education, Speech and Related Services at Salisbury Elementary; Preschool for Salisbury Children; Before- and After-School Care for Salisbury Children, and Child Care…; What Salisbury's Town Pages Show for Children After School; Salisbury Free Library; Salisbury Elementary's School Day and Drop-Off | 16 | 46 | 6 | 4.8 MB |
| **Total** | | **44** | **141** | **23** | **13 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.53 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Salisbury"`): 141 facts, 23 tables, 23 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 35 partial, 24 full, 1 data only.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Merrimack Valley 116, town Salisbury 16, district Concord 7, (no place) 2.
- **Pending facts:** 8 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 13 MB; each is under 100 MB.
- **Quotes:** 535 of 579 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Salisbury Elementary fifth graders may begin a woodwind, brass or percussion instrument in 30-minute small-group lessons… (`salisbury-elementary-and-families.md` fact 3) | `raw/elementary/ses-handbook-2026-27.txt`: every figure in the fact found in the saved copy |
  | At the November 2 meeting a Salisbury resident commended the board for creating the committee and urged it to move quick… (`money-and-governance.md` fact 2) | `raw/money/mvsd-board-packet-2026-12-07-excerpt.txt`: every figure in the fact found in the saved copy |
  | Salisbury Elementary's handbook tells a parent who suspects a child has a disability to contact the child's teacher or t… (`salisbury-elementary-and-families.md` fact 2) | `raw/elementary/ses-handbook-2026-27.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 21 facts have every figure there; 3 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 72 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| MVHS students can learn "welding and heavy equipment" at the CRTC (P4.1) | **Welding yes, heavy equipment no.** The CRTC lists Welding and Construction Trades (which includes MIG welding) and no excavation or heavy equipment operating program; the only heavy… |
| MVHS "still lets" older students leave for daytime emergency calls (P8.2) | **No such rule is written.** MVHS's attendance rules name no emergency-call absence; Salisbury's Explorers Post 74 is open to ages 14–21 and says it lets members respond to fire incidents,… |
| MVHS has "JROTC, shop, or civic programs" that may have been "scaled back" (P12.2) | **No JROTC found.** No MVHS document names JROTC or any military science course; shop is two courses (Art of Woodworking, Dare to Repair) plus engineering, and civic groups include Student… |
| The Learning Center "is treated like a punishment" (P13.3) | **Not how the district describes it:** it is the district's alternative middle and high school for students "who benefit from a smaller setting"; placement is a top-tier,… |
| NHTI or "Running Start" classes are or aren't free (P16.2) | **The sources conflict.** Running Start is now "Early College." MVHS's counseling page says the first four classes are free; its Program of Studies says $150 a course with two covered by a… |
| A "new alternative high school program at the Learning Center" (P19.1) | **No new program found.** The Learning Center is the district's existing alternative school for grades 6–12; the board voted in November 2025 to keep it, and the 2026 report names a new… |
| Counselors reach out "before a kid fails a class" (P19.3) | **No document says so.** Teachers are expected to post grades weekly and report cards come each semester; the school's Pyramid of Student Support starts with teacher steps and referral to… |
| Salisbury Elementary has "around 60 kids" (P1.1) | Yes: 63 students on October 1, 2026 (kindergarten 7, grade 1 11, grade 2 6, grade 3 17, grade 4 11, grade 5 11), 62 in 2025 and 64 in 2024-25 (site data), against a 2021 study capacity of… |
| The district might close it and bus children "down to Penacook or Boscawen" (P1.1) | Not proposed, but the subject is open. No document names Salisbury Elementary for closing. On November 2, 2026 the board created an Ad Hoc Committee on Elementary Consolidation (no school… |
| "More than half" of the tax bill is school (P2.1) | Yes: the two school rates are $11.31 of $17.96 (63.0%) in 2026, and the local school rate alone is 56.0%. |
| "Every year" the bill goes up (P2.1) | The total rate rose from $16.20 (2023) to $16.21, $17.91 and $17.96, but Salisbury's local school tax was nearly flat ($2,534,330, $2,526,395, $2,553,138 for 2024 to 2026); the 2025 jump… |
| Salisbury has "only a handful of kids" yet pays a lot (P2.1) | Salisbury pays for all its resident students, 151 in 2025-26 (7.06% of the district's average daily membership), not only the 62 to 63 at Salisbury Elementary; its gross share is $22,728… |
| Merrimack Valley taxpayers are "being asked to chip in" for Memorial Field (P2.3) | Not supported. Memorial Field is a City of Concord park; the city and the Concord School District share the planning cost and the school district has paid from its own trust funds. None of… |
| Homeschool "yearly evaluations" go to the town or SAU 46 (P6.2) | Neither: since July 1, 2026 New Hampshire requires no declaration, portfolio or yearly evaluation; the district's 2018 policy IHBG still describes a notice and an evaluation, which the… |
| Compare quality with Hopkinton or Bow (P7.1) | The site's data show: Salisbury Elementary's grades 3–5 were above Merrimack Valley's and Hopkinton's in proficiency in 2026 (62% math, 83% reading) but below on growth (41 and 40, against… |
| The district is "holding onto half a million bucks" (P10.2) | Correct: $500,000 of a $2.3 million unassigned balance was kept on September 14, 2026 under the 2025 vote (193 to 153); Salisbury's selectmen were told the other $1.8 million goes back to… |
| "Five towns in SAU 46" (P12.3) | Merrimack Valley has five towns (Boscawen, Loudon, Penacook, Salisbury, Webster); SAU 46 also serves Andover's separate district. |
| The towns "never agree on the school budget" (P12.3) | The budget passed at each of the last three annual meetings: 124 to 80 (2024), 267 of 517 (2025, after a vote to cut it 294 to 255) and 352 to 104 (2026). The minutes give district-wide… |
| The budget vote is "in person in March" (P15.1) | Yes: Thursday evening, March 5 in 2026, at the high school in Penacook; absentee ballots count only in the election of officers (one Salisbury absentee ballot in 2026, six in 2025). The… |
| Salisbury's taxes rise faster than Andover's or Warner's "because of the five-town district formula" (P15.2) | The school tax rose less in Salisbury (25.4% from 2019 to 2025) than in Andover (32.8%) or Warner (43.1%). Andover isn't in the Merrimack Valley formula (it runs its own K–8 school), and… |
| An EFA family can still use Merrimack Valley's band and sports (P6.1) | At the middle school, yes (full access to teams and clubs; up to three class periods, with band a class), under RSA 193:1-c as changed on August 18, 2026; the board's June 2026 EFA cost… |
| The board is "looking at outsourcing the buses because they can't find drivers" (P2.2) | **Yes, with a second reason on record.** On November 2, 2026 the board voted (one member opposed) to issue a request for proposals; the transportation committee reported the district "down… |
| Outsourcing might or might not "save us taxpayers money" (P2.2) | **Not known yet.** No bid exists before December 18. The RFP states no savings figure. The only figure on record is First Student's own April 2026 estimate of $300,000 to $500,000 a year,… |
| "A 60-kid school to a 450-kid building" (P3.2) | **Close.** SES had 63 students on October 1, 2026 and MVMS 472 (466 in 2024-25 against SES's 64), about 7.5 times as many (school-programs-after-grade-6 1). |
| The district "ran over budget on contracted paraprofessionals" (P3.3) | **Yes, and it grew.** The special education function was $183,719.24 over budget after commitments on October 28 and $454,470.28 over on November 30, 2026, driven by a purchased-services… |
| The overspend means the district will "cut back on one-on-one aides next year" (P3.3) | **No source says so.** The board ordered an outside special education review; administration is meeting "to examine cuts should it be necessary" at the March annual meeting; an IEP team,… |
| A late bus runs from Penacook back to Salisbury (P4.2) | **No.** MVMS says "There is no late bus"; the 2026-27 budget has $0 for "SALARY LATE BUS - MS" and "- HS"; a news report says the board cut "a late bus" in March 2025… |
| The bus garage might set up "a steady drop-off schedule" at the grandparents' house (P5.1) | **Not as a posted option.** A written, dated request with three days' notice can get a child on another bus if there is room; regulation EEA-R approves assignment changes "for the year,… |
| A call for a delay or early release comes at a known time (P5.2) | **No time is posted.** The district says "sometimes the night prior but more often in the early morning hours"; an older regulation says "approximately 6:00 a.m."… |
| A snow day may count as a remote learning day, or the district will "make it up in June" (P8.3) | **Both exist.** The superintendent chooses; a closing that isn't a remote day "will be made up at the end of the school year or during recess periods," and the calendar reserves June… |
| Penacook and Loudon "have way more kids" (P11.2) | **Yes.** On October 1, 2026 SES had 11 of the 165 fifth graders in the district's five elementary schools (6.7%); Penacook had 51 (30.9%) and Loudon 39 (23.6%)… |
| Counseling and behavior support exist at SES and MVMS (P13.1) | **Yes, in modest form.** SES lists one counselor (marked shared) and no social worker or psychologist; MVMS lists two school counselors, a student and family outreach counselor and a… |
| Two buses on different days for a 50/50 family (P14.1) | **No posted rule either way.** The district's policy EEA says the district isn't required to bus beyond the school's attendance area; a rider needs a written request, and… |
| Separate Alma logins and emails for both parents (P14.2) | **Not posted.** The high school says "all students and parents will be issued ALMA log-in credentials"; the registration form has an email line for each residence; MVHS's handbook says… |
| Early algebra, or classes at the high school, for a 7th grader (P17.1) | **Not shown.** MVMS lists one math course per grade and reported one Algebra I class, taken in grade 8 (16 students in 2023-24); honors Algebra I starts in grade 9 at MVHS (Webster file,… |
| A long morning ride "from the far end of Salisbury" (P20.2) | **About an hour for the first riders.** Both Salisbury middle and high school routes pick up first at 6:25 a.m. and reach MVMS at 7:25 (60 minutes) and MVHS at 7:22 (57)… |
| A bus stop can be "ready for the first day" if registered in time (P20.3) | **Stops are planned from an enrollment list in early July,** approved in August, and the 2026-27 route sheets were dated August 25 for an August 27 start; no registration deadline is… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Loudon file `Loudon/middle-and-high-school.md`, school-programs-after-grade-6 11:** it records the superintendent's "six free credits" at NHTI; NHTI's own Take Two page says two free classes (tuition and the comprehensive fee for classes up to 8 credit hours) for the 2026 graduates of three schools, with a FAFSA and 6 credit hours (school-programs-after-grade-6 7 here).
- **Webster file `Webster/merrimack-valley-high-from-webster.md`, school-programs-after-grade-6 7:** the Learning Center's site is unchanged on December 5 (no admission steps); the 2026 annual report's page 25 adds the High School Prep class and new staff (school-programs-after-grade-6 9 here).
- **Boscawen file (`town/Boscawen/support-and-choices.md`, district-transportation 1-3 and table boscawen_mv_bus_stop_ride_minutes_2026_27):** the Bus 18 PM stop its summary shows as "[other stop]" at 3:24 p.m. reads "W Salisbury & Scribner's" on the sheet (the corner of West Salisbury Road, Buckhorn Road and Scribner Road), and the Bus 19 stop at 6:25 a.m. that it shows as "[other stop]" is a store on Old Turnpike…
- **Webster file (`town/Webster/money-and-governance.md`, district-budget-and-cost 2) and Loudon file (`town/Loudon/loudon-elementary-and-families.md`, district-special-education-services 1):** the special education overage they report ($183,719.24 on October 28) had grown to $454,470.28 on November 30, 2026 (table buses_special_ed_function_over_budget_2026_27 here; the Salisbury money file, district-budget-and-cost…
- **Loudon file (`town/Loudon/money-and-governance.md`, district-transportation 4):** it found no district source on whether routes were combined or delayed in 2026-27; the October 19 note that "routes within the walk zone may need to be canceled" and the November 2, 2026 count of vacancies are in district-transportation 8 here.

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: drive.google.com (4), education.nh.gov (3), www.andover-nh.gov (2), sites.google.com (2), www.fns.usda.gov (2), heavyconstructionacademy.com (1), www.constructionequipmentguide.com (1), www.salisburynh.org (1), docs.google.com (1), help.getalma.com (1), support.getalma.com (1), ses.mvsdpride.org (1), cpo.soar.com (1), www.education.nh.gov (1). Chrome pass, December 5, 2026 (one Sonnet agent for Stoddard, Westmoreland, Salisbury, Danbury and Sandwich): 2 facts added: NH DOE's SAFE round-four page (702 applications, $8 million awarded, $150,000 cap per school) and the state's NH Rocks modern-band release. iPlatform confirms the Salisbury Elementary count (63). The round-four award list, the approved-programs list and the 2025 NH Rocks follow-up are PDFs on blocked hosts and were not read.
