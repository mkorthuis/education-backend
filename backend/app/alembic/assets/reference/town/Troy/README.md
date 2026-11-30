# Troy: Research for Ask NH Education Facts

Cited facts and figures for answering Troy, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered November 29, 2026, in the fourth ToLoad batch of this session. Troy's students attend Troy Elementary School in town, then Monadnock Regional Middle and High School in Swanzey (grades 7–12), all in the Monadnock Regional School District (SAU 93, six towns), with the Cheshire Career Center at Keene High for career programs.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `monadnock-high-and-choices-from-troy.md` | 8 fact topics, 16 facts and 2 number tables.; Questions answered wholly by earlier files and the site's data; No new topic proposed. | 8 | 18 | 2 | 7.6 MB |
| `money-and-governance.md` | Troy's bill; Cutler; Say in the district; Deliberative session; Another bond | 12 | 51 | 7 | 8.5 MB |
| `troy-elementary-day-and-families.md` | Troy's Preschool, From Troy School to Emerson; Kindergarten Day Length by District; Kindergarten Registration by District; Troy Elementary's Hours, Drop-Off, Beyond the Bell and End-of-Day…; Troy Elementary's Buses, Missed Rides and Storm Calls; Troy's Town Roads and Winter Plowing; Meals at Troy Elementary; Chromebooks at Troy Elementary; Home Internet in Troy | 14 | 54 | 2 | 2.6 MB |
| `troy-elementary-support-and-monadnock-middle.md` | Buses From Troy to Monadnock Regional Middle High School, and the…; Troy Students' Move to Monadnock Regional Middle School; Sports and After-School Options for Troy's Middle School Students; Paraprofessionals, Speech Staff and the IEP Move From Troy to MRMHS; Troy Elementary's Classes, Enrollment and Staff Changes; Troy Elementary's Renovation and Building; Troy's PTO and Volunteering; Visiting Troy Elementary; Reading Help, Progress Reports and Tutoring at Troy Elementary | 13 | 57 | 4 | 14 MB |
| **Total** | | **47** | **180** | **15** | **32 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.02 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Troy"`): 180 facts, 15 tables, 15 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 41 partial, 18 full, 1 data only.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Monadnock Regional 126, town Troy 42, (no place) 5.
- **Pending facts:** 0 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 32 MB; each is under 100 MB.
- **Quotes:** 422 of 428 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | The district's homeless-resources brochure (revised July 30, 2025) lists End 68 Hours of Hunger at 603-352-6575 as "Non-… (`troy-elementary-day-and-families.md` fact 4) | `raw/elementary/mrsd-homeless-resources-brochure-rev-2025-07-30.txt`: every figure in the fact found in the saved copy |
  | For 2025-26, Troy's kindergarten and preschool online registration opened March 10, 2025 at the district's Alma Start si… (`troy-elementary-day-and-families.md` fact 1) | `raw/elementary/newsletters/troy-newsletter-2025-03-excerpt.txt`: every figure in the fact found in the saved copy |
  | Monadnock Regional's homeless-student page and its July 30, 2025 brochure say a child living "doubled-up with family or… (`troy-elementary-day-and-families.md` fact 1) | `raw/elementary/mrsd-homelessness-mckinney-vento.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 19 facts have every figure there; 6 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 40 derived facts were skipped.
- **Done in review:** two agents' files both defined the number table `troy_students_by_school_oct_2025`, which stopped the loader; the one in `monadnock-high-and-choices-from-troy.md` is now `troy_students_by_school_and_district_totals_oct_2025`.

## Premises checked

| Question says | What the sources show |
|---|---|
| A "this year" share of the Troy bill goes to Monadnock (P4.1) | Troy's 2026 rate was not set on November 29, 2026. For 2025 (set November 21, 2025) the town's own chart gives local school 42.0%, state school 5.4%, total school 47.35% of $21.54. |
| Cutler's closing saved money, or taxes still went up (P4.2) | Taxes went up before Cutler closed: Troy's rate rose 15.9% in 2025, with the local school line up 6.2% and the town's line up 31.3%. The district's business administrator said the merger… |
| Troy residents have to "drive all the way to Swanzey" for the deliberative session (P4.3) | Right. The session was held in the Monadnock Regional Middle-High School auditorium in Swanzey in 2023, 2024 and 2026, about 10.2 miles (15 minutes) from Troy Town Hall (derived). Troy… |
| There is no middle school in Troy (P7.2) | Right. Troy Elementary is pre-K to grade 6; grades 7 and 8 are at Monadnock Regional Middle School in Swanzey (50 Troy students on October 1, 2025). No source explains the reason; how Troy… |
| "Its own school board" (P7.3) | Wrong. Troy has no school board of its own; it has 2 of the 13 seats on the Monadnock Regional board, which also runs Swanzey, Fitzwilliam, Gilsum, Richmond and Roxbury's schools. |
| Comparing Troy with Swanzey, Fitzwilliam and Jaffrey (P15.1) | School results are in the site's data. On 2025 taxes Troy's total rate was the highest of the four ($21.54), but its local school rate on equalized value was the lowest ($7.74). |
| Troy homes sell slower because of school ratings (P15.2) | Not testable. NH REALTORS(R) publishes no October 2026 report for Troy ("The report requested is not available for this area"), and no source ties selling time to ratings. 83.7% of Troy's… |
| "Another big school bond" (P15.3) | None is proposed. The draft March 2027 warrant has no bond article, and the Finance & Facilities Committee said the district had "agreed not to bring any large warrants to the voters." A… |
| Swanzey has "way more residents" (P20.1) | Right on voters (4,803 against Troy's 1,486), pupils (54.4% against 16.1%) and seats (6 against 2). Troy's seat share equals its voter share (15.4%). |
| The district's budget is rising (P20.2) | Right: +3.36% for 2026-27 ($40,874,456). Special programs are 23.7% of it and rose 1.7%; regular programs rose 4.4% (derived). Out-of-district tuition alone can't be separated from other… |
| A plain-English breakdown of the cost per student at Troy Elementary exists (P20.3) | Not found. The district publishes cost per pupil for the whole district and by level, not by school; its budget has separate Troy lines, in budget books not yet posted. |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Swanzey (`town/Swanzey/support-daily-life-and-choices.md`, district-homeschool-access 2):** the district's own policy AB uses "any other state-based education program," which is broader than the athlete handbook's list (district-homeschool-access 1 here). Swanzey's note that the EFA feed had Troy at 29 is now 28 (town-school-options-nearby 4 here).
- **Keene (`town/Keene/choices-and-adult-learning.md`, town-school-options-nearby 6):** MC2 now has a page addressed to Troy families, and 10 other towns' pages, at https://mc2school.org/competency-based-education/troy-nh/ (and the same path with another town's name). Keene's file says MC2 "grew from a program of choice inside the Monadnock Regional School District that ran from 2002 to 2010"; MC2's school profile…

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: go.boarddocs.com (4), www.education.nh.gov (4), troy.nh.gov (3), www.facebook.com (3), troy.mrsd.org (3), mrmhs.mrsd.org (2), www.mrsd.org (2), nh01912397.schoolwires.net (2), unh.academicworks.com (1), www.nhcf.org (1), studentaid.gov (1), ftp.granit.unh.edu (1), www.fidiumfiber.com (1), communitynetworks.org (1). Not yet opened in a browser. Browser pass November 29, 2026: BoardDocs policies were read in Chrome and the rest of the list is marked in each file's Not retrieved.
