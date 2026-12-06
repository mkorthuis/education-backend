# Lyndeborough: Research for Ask NH Education Facts

Cited facts and figures for answering Lyndeborough, NH residents' questions on the Ask page (nhfacts.com/ask). The questions are 20 resident profiles with 3 questions each, numbered P1.1 to P20.3 in `questions.md`. The people are invented. The research is in the 4 files below, in the reference library's format.

Gathered December 5, 2026, in the fifth ToLoad batch of this session. Lyndeborough is a small Hillsborough County town (about 1,600 people in the Census estimates) that forms the Wilton-Lyndeborough Cooperative School District (WLC), SAU 63, with Wilton. Lyndeborough Central School (LCS) serves preschool and kindergarten in Lyndeborough; Florence Rideout Elementary School (FRES) in Wilton serves grades 1 to 5; the Wilton-Lyndeborough Middle School (grades 6–8) and Senior High School (grades 9–12) share a building in Wilton, with career programs at Milford's Applied Technology Center. The district decides its budget at a traditional annual meeting. Wilton's research, already done, holds the district-wide facts.

## Files

| File | What's in it | Topic sections | Facts | Tables | Raw copies |
|---|---|---|---|---|---|
| `lyndeborough-central-and-families.md` | Kindergarten Entry Age at Lyndeborough Central School; Pre-K Enrollment and Staffing at Lyndeborough Central School; Lyndeborough Central's Hours, Before-School Hours and Snow-Day Make-Up; Child Care for Lyndeborough Central Families; A Move Between Lyndeborough and Wilton; Bus Runs on Lyndeborough's Roads, the Ride to Florence Rideout and…; Lyndeborough's Gravel Roads and Winter Road Work; Police, Fire and Ambulance for Lyndeborough Central and Florence…; Safety Days and Drills at Lyndeborough Central and… | 15 | 43 | 3 | 1.8 MB |
| `money-and-governance.md` | Tax cap; Lyndeborough's share; Closing LCS; Splitting the cooperative; Open enrollment; December 2026 (read in Chrome on December 5); Leadership | 12 | 41 | 4 | 0.4 MB |
| `support-choices-and-daily-life.md` | Registration for WLC Teams; Entering WLC From Another School or Home Education; Moving Into WLC, Residency Proof and Records; Which Address Counts When Parents Live Apart; Bus Service When Parents Live in Different Towns; Special Education Transportation and Whom to Call; How WLC Reaches Both Parents; Where Phones Stay at WLC; Counseling at Registration and Mental Health Help for Lyndeborough | 13 | 39 | 1 | 7.2 MB |
| `wlc-high-and-pathways-from-lyndeborough.md` | Welding and Trades Programs Open to WLC Students Beyond Milford; WLC's Technology Education (Shop) Teacher; Sixth Graders and Twelfth Graders, Military and Online Options, Dual…; Art, Music, Theater, Robotics, Math Teams and Advanced Math at WLC; WLC Team Eligibility, Teams Without Partners and Fall 2026…; NHIAA's Minimum Academic Rule for Playing High School Sports; WLC Middle and High School Results Next to Hillsborough County,…; AP, SAT and Plans After High School at WLC, Milford High and Souhegan; WLC… | 11 | 48 | 5 | 11 MB |
| **Total** | | **51** | **171** | **13** | **21 MB** |

`brief.md` is the brief the research agents worked from. 4 agents (Sonnet) used about 2.22 million tokens.

## Checks

- **Parser:** all 4 files pass the backend's parser (`tools/check_mine.sh "Lyndeborough"`): 171 facts, 13 tables, 13 linked to a topic.
- **Coverage:** every question is addressed (facts or a written gap): 29 partial, 30 full, 1 data only.
- **Topics:** no new topics flagged by the loader.
- **Places:** district Wilton-Lyndeborough Cooperative 133, town Lyndeborough 25, (no place) 8, town Wilton 3, district Contoocook Valley 1, town Hancock 1.
- **Pending facts:** 20 (notes that say draft or pending: they cite draft minutes or draft budgets, as the notes say).
- **Raw folders:** the 4 total 21 MB; each is under 100 MB.
- **Quotes:** 521 of 575 quoted passages found word for word in the raw copies (the rest are table text, quotes of library files and quote-pairing artifacts).
- **Spot checks** (main session):

  | Fact | Checked against |
  |---|---|
  | Under Article 4 the Wilton-Lyndeborough Cooperative pays no tuition for a resident student who attends another district'… (`money-and-governance.md` fact 2) | `raw/money/wlc-oe-hearing-minutes-2026-02-10.txt`: every figure in the fact found in the saved copy |
  | The Lyndeborough Police Department has one full-time chief and four part-time officers (one more position open), answere… (`lyndeborough-central-and-families.md` fact 1) | `raw/lcs/town/town-emergency-services.txt`: every figure in the fact found in the saved copy |
  | Under Article 4 the Wilton-Lyndeborough Cooperative can admit non-resident students up to 10% of its grades 1-12 enrollm… (`money-and-governance.md` fact 1) | `raw/money/wlc-district-meeting-minutes-2026-03-07.txt`: every figure in the fact found in the saved copy |
- **Figure check:** a script looked for each dollar amount and percentage of every non-derived fact in the raw copy its note cites: 28 facts have every figure there; 10 facts have a figure it couldn't find (mostly rounded amounts, figures read from page images and figures split across several sources), and 29 derived facts were skipped.

## Premises checked

| Question says | What the sources show |
|---|---|
| "This new school tax cap from the November vote" is kicking in (P2.1, P20.1) | Not for WLC. The question needed 60% across both towns; Lyndeborough voted 61.3% yes on election night (524 to 331; 60.9% after the recount) but the district total was 59.75% after the… |
| Money goes every year to "parking lot, roof or locker rooms" (P2.3) | The capital plan does list them, and voters have added to the building reserve every year since at least 2019 ($60,000 to $275,000 a year). The plan spreads each item's cost over 5, 10 or… |
| "The town" voted to clamp down on outgoing open enrollment (P3.2) | It was a vote of the cooperative's voters from both towns at the district meeting on March 7, 2026, by voice vote (no count). The School Board recommended it 8-0-1 and the Budget Committee… |
| The school share of the bill goes up every spring (P4.1) | Mostly. Lyndeborough's net share rose in 6 of the 7 years from 2019 to 2025, but the school rate per $1,000 fell in 2020 and 2025, when property values were updated (site data; derived… |
| The buildings are "half-empty" (P4.2) | Can't be checked: no building capacity figure is published. The district counted 524 students on February 13, 2026 (LCS 49, Florence Rideout 198, middle school 128, high school 149); a… |
| Tuition students from Greenfield or neighbors lower taxes (P4.3) | No source shows students from Greenfield. WLC reported 8 new middle and high school students for 2026-27, 2 from Mason (Wilton file); the budget counts about $9,000 a year in tuition… |
| The support staff contract "pass[ed] cleanly" (P7.1) | It passed by voice vote on March 7, 2026, but after an impasse reported January 6, a mediation on January 23 and a board ratification on February 3. Where staff go isn't tracked in any… |
| There is talk of closing LCS and moving kindergarten to Florence Rideout (P7.2) | Yes, in the board's minutes of January 6, January 20 and February 17, 2026 and in an October 6 request for a cost study; on November 9 the board said consolidating "is at a standstill." |
| The budget is a "40-page PDF" (P7.3) | The March 7, 2026 presentation is 22 slides; the 2024-25 annual report is 58 pages. |
| "Almost $20,000 a kid" (P14.1) | It matches NH DOE's FY2022 ($19,664) and FY2023 ($20,022) figures, and the district's "approximately $20,000" tuition figure in 2026. NH DOE's FY2025 figure is $24,590 and the district's… |
| The cooperative might split (P14.2) | No proposal or study found; state law sets the process (library `gov-cooperative-withdrawal`). |
| Turnover among teachers and principals (P18.1) | The principal and superintendent jobs have changed often (district-classrooms-and-staff 3-4); 2025-26 teacher turnover is in Wilton's file. |
| Public schools "good enough" (P19.1) | A judgment; the site's data, Wilton's file and the district's own statements are gathered (data only). |
| Kids may "have to bus somewhere else for CTE" (P2.2) | **Largely correct for full programs.** WLC's own hands-on courses are half-credit electives (Woodworking and Design, Engineering Design and Problem Solving, Math for the Trades); two-year… |
| WLC against Souhegan or Milford for AP and a competitive college (P3.1) | **WLC runs fewer AP courses.** It ran 1 AP course in 2025-26 and 2 in 2026-27, against 6 at Milford High and 16 at Souhegan; in 2026 its grade 11 SAT-based results were 49% proficient in… |
| "Everything focused on sports and core classes" (P9.2) | **Not supported.** WLC lists art, music and musical theatre electives, a Drama Club that staged "Pippin" in April 2026, band, chorus, a Dance Team and an Art Club; one art teacher and one… |
| Small teams may need to combine with another school (P10.1) | **All of WLC's listed teams are its own.** No cooperative partner appears in NHIAA's 2026-27 lists; swimmers practice with Milford but compete for WLC (Wilton). WLC's profile calls tennis… |
| An 11th grader can take dual-enrollment college classes through WLC without full tuition (P10.2) | **Yes.** College Composition 101 and 102, Honors Pre-Calculus, Quantitative Reasoning with Algebra II and Honors Statistics I are Early College courses open to grades 11–12; the course… |
| JROTC at WLC (P12.1) | **None found.** No WLC document names a JROTC program; the military-related items are the grade 10 ASVAB test, 7.5% of graduates enlisting and a student request for a "military history… |
| Sixth graders may be "kept separate" from twelfth graders (P13.1) | **Partly.** Lunch and recess are at different times (middle school lunch ends 22 to 30 minutes before high school lunch begins), but all grades share one entrance and hallways, start at… |
| WLC scores "compared to the rest of Hillsborough County" (P13.2) | **Mixed, mostly at or below the middle.** In 30 results of 2024–2026, WLC was above the county school median in 12 and below it in 18 (math below in 10 of 12), and grade 8 reading was… |
| A robotics club, science fair or advanced math track (P13.3) | **Robotics and math teams are listed; no science fair found.** The handbook lists middle and high school robotics teams ($1,275 budgeted), a high school Math Team and a MathCounts team;… |
| Practical classes such as personal finance (P14.3) | **Yes.** A half-credit Financial Literacy course (Consumer Math for the classes of 2025–2029) is required in grade 11 or 12 and covers budgets, mortgage payments, college debt and… |
| VLACS for an AP class or language during a study hall (P15.1) | **Allowed with the counselor's permission, but the study hall rule isn't stated.** VLACS courses need the counselor's permission and core classes must first be tried at WLC; study halls… |
| "One counselor" for FAFSA, scholarships and essays (P15.2) | **Correct for grades 9–12.** One counselor serves the 157 high school students (derived), a second serves the middle school, and Granite Edvance offers free FAFSA appointments… |
| School credit for a part-time job or internship (P15.3) | **Not for an ordinary job.** No course gives credit for a job; an internship or apprenticeship can earn pass/fail credit through a pre-approved extended learning opportunity… |
| Middle schoolers bring laptops home every night (P19.2) | **Not documented.** WLC lends Chromebooks, ninth graders were cleared to take them home in 2016, and the board discussed "moving away from 1:1" in 2026, but no source states a middle… |

## Corrections and additions to earlier files

From the agents' "For another file" sections:

- **Wilton `wlc-high-and-matc.md` district-attendance-zones-and-transfers 2** says the district hasn't posted the March 7, 2026 minutes and the vote count is unknown; the minutes are posted, and Article 4 passed "by voice vote" with no count (district-attendance-zones-and-transfers 1 here). Wilton's `README.md` says the same.
- **Wilton `money-and-governance.md` district-tax-and-state-aid 2 and Not retrieved:** the inputs for the 2026-27 split of 30.26% weren't found; district-tax-and-state-aid 3 here derives the valuation half from NH DOE's FY2027 data.
- **Wilton `money-and-governance.md` district-consolidation-history 2:** the November 9, 2026 remark that consolidating is "not feasible" follows a January to February 2026 discussion of closing LCS in the board's minutes (district-consolidation-history 1-4 here), which that file doesn't mention.
- **Library `state-issues.md` budget-question-2-2026-results:** WLC's Question 2 total was 59.75% after the recount (Wilton's file); the library's 59.9% is the election-night figure.
- **Library `district-practices.md` budget-form-and-vote-dates 144 (Wilton-Lyndeborough):** the 2026 annual meeting was March 7 and the election March 10 (also in Wilton's file); the 2027 dates are March 6 and March 9.

## Browser pass

The files' "Not retrieved" sections list pages that refused the agents (HTTP 403 or a bot check) or need a sign-in. Sites named, with the number of mentions: www.sau63.org (8), lcs.sau63.org (3), town.lyndeborough.nh.us (2), jatarbelllibrary.org (1), www.revenue.nh.gov (1), career.com (1), www.applitrack.com (1), scholars.unh.edu (1), wcmhs.sau63.org: (1), www.highmowing.org (1), www.butlersbus.com (1), www.jatarbelllibrary.org (1), wcmhs.sau63.org (1), education.nh.gov (1). Chrome pass, December 5, 2026 (one Sonnet agent for Greenfield, Temple, Lyndeborough and Mason): 13 facts added. SAU 63's policies (all 403 before): EEA-R, GBCD, IJOC, the Substitute Applicant Process, JH, JRA, JLP, IC, IMBA and JICL; the December 1 board minutes (the SAU budget under HB 564, $1,088,362 proposed with a December 15 hearing; the first FY28 draft, $17,538,054; Francestown's draft tuition agreement); and ConVal's posted paraprofessional pay ($18.25 to $26.25 an hour). Corrected: policy JH defines habitual truancy as ten half-days of unexcused absences, and the policies confirm the volunteer fingerprint rule.
