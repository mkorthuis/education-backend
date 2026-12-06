# Mason Elementary's Day, Preschool and Families

Part of the Mason research (town/Mason). Gathered December 5, 2026.

## Summary

This file covers how a Mason family's day works at Mason Elementary School (preschool to grade 5, 13 Darling Hill Road): the integrated preschool and its wait list, the kindergarten birthday cutoff, the before- and after-school care that Healthy Kids Programs runs at the school and its 2026-27 prices, what happens on workshop days and early releases, school meals and their prices, free and reduced-price meal applications, drop-off and dismissal, bus runs and a missed bus, homework, how the school reaches families (paper, phone and the Alma portal), the school calendar and holidays, volunteers (including seniors), baby and toddler child care near Mason, and the Mason Public Library.

- **12 topics, 63 facts and 5 number tables.** Places: `district Mason` for the school, the preschool, meals, buses, calendar and communication (SAU 89 serves only this district); `town Mason` for child care, the library, summer care and the Friends Program's volunteer list.
- **New data concepts:**
  - the before- and after-school care's hours, monthly prices, discounts and closure rules, with a derived monthly cost for a family using both (table `day_healthy_kids_mason_prices_2026_27`);
  - the 2026-27 weekdays with no school, set against the care program's closure rule (table `day_no_school_weekdays_2026_27`);
  - Mason's meal prices and the two pages that disagree on reduced-price breakfast (table `day_meal_prices_2026_27`);
  - the two elementary bus runs of 2026-27 with derived ride lengths (table `day_elementary_bus_runs_2026_27`);
  - drive times from the school to the nearest licensed centers with infant and toddler places and to Head Start (table `day_infant_toddler_centers_near_mason`).
- **Main sources:** the 2026-27 Mason Elementary student handbook (revised August 11, 2026); the SAU 89 website pages on the preschool, before and after school care, food service, hours, closings, forms, Alma, the principal's newsletters, the Mason School Club and the bus routes; SAU 89 policies EEAB, EFC, IJOC, IKB and JEB; the 2026-27 school calendar; the Healthy Kids Programs Mason page; the Mason Public Library's own site; the Friends Program's Foster Grandparent page.
- **Derived figures:** monthly care cost for a family using both programs; ride lengths on the two bus runs; road miles and drive times to child care centers (OSRM router, school and center coordinates from the site's database); weekdays off in each calendar block.
- **Premises checked:**
  - "An integrated preschool with a wait list for 2027-28" (P1.1): correct. The preschool page says "There is a wait list for the 2027-2028 school year." No number of places, deadline, tuition or ordering rule is posted; the handbook says tuition and space requirements are given "on a case-by-case basis by calling the Main Office."
  - "Wiggle room on the September 30 cutoff for an October birthday" (P1.2): the cutoff is correct (age 5 before September 30), and Policy JEB lists no early-entrance exception or appeal for a resident child. Its only later date, December 31, is for incoming transfer students. State law sets no entry age and kindergarten is optional (library `kindergarten-rules` fact 5).
  - "A before- and after-school program" (P1.3): correct. It is run by Healthy Kids Programs, a company based in Fishkill, New York, not by the district. Before school opens at 7:00 a.m.; after school runs to 6:00 p.m. It serves kindergarten to age 12, so it does not serve preschoolers.
  - "Child care for babies and toddlers; none licensed in Mason" (P11.2): correct. The state's search lists one Mason program, school-age only. The nearest licensed centers with infant and toddler places are in Brookline, about 6.3 to 6.5 road miles and 16 minutes away (derived).
  - "School drop-off and pickup right on the main road" (P11.3): not confirmed. The district gives the school's address as 13 Darling Hill Road and mentions no Route 31 frontage, crossing guard, school zone or drop-off loop. The library's own address is also on Darling Hill Road (the Mann House, "in the center of Mason").
  - "Early release and teacher workshop days" (P13.3): the 2026-27 calendar has 3 workshop days during the year (October 9, November 3, March 9), a conference day (November 24) and no scheduled early releases. Healthy Kids says "No care on half days, holidays, snow days, or school closures," and its Schools Out program for 2026-27 is "Coming Soon."
  - "A carpool network after a missed bus" (P16.1): none found. The district's rules say a student rides only the assigned bus unless the parents arrange otherwise in writing, parents may drive their children, and one-day bus changes must be requested in writing in advance.
  - "Homework in grades 1 and 2" (P16.2): no minutes or amounts are posted for any grade. Policy IKB requires each teacher to give a written class homework policy before assigning any.
  - "A hot lunch costs ..." (P16.3): $3.05 for full price in 2026-27 (reduced price 40 cents), including milk or juice.
  - "Paper flyers and calling the front office" (P18.2): yes. Forms are "sent home with your child" on request, hard copies of the First Day Packet are still given out ("we plan to gradually phase out paper forms"), and the front office is open 8:00 a.m. to 4:00 p.m.
  - "Religious and cultural holidays" (P19.2): the 2026-27 calendar names only federal and seasonal breaks and no religious holiday. The handbook excuses an absence for "a bona fide religious holiday." No other process is posted.
  - "After-school library programs at the Mason Public Library" (P15.3): not found. The library's site lists Tot Time, a Tweens Book Club, children's story time and a summer reading program, but no after-school schedule (its calendar and hours load by script and were not readable).
- **Questions answered wholly by earlier files:** 0 of 15. The library supplied the preschool wait list, the kindergarten cutoff, hours and registration (`district-practices.md` district-preschool 67, kindergarten-entry-cutoff 62, kindergarten-day-length 25, kindergarten-registration 50) and state rules (meals, kindergarten, volunteers, homework, tutoring); these are pointed to, not repeated.
- **Main gaps:** no preschool tuition, number of places or wait list length; no availability or wait list for Healthy Kids at Mason; no traffic or drop-off safety information; no homework minutes; the library's hours and calendar, the Town of Mason's pages and Milford's Wadleigh Memorial Library (HTTP 403); no school-run summer tutoring found; several scanned policies (meal charging, attendance, summer activities) not transcribed.
- **Proposed shared topic:** none.
- **Spot checks:** see the end of "Not retrieved".

## Persona questions

| Question | Answered by | Coverage | Notes |
|---|---|---|---|
| P1.1 Getting into the integrated preschool, and how fast spots fill | district-preschool 1–5; library: district-practices district-preschool fact 67 (wait list for 2027-28, how to join), kindergarten-registration fact 50; site data: enrollment by grade | partial | Join the 2027-28 wait list through the school secretary at 603-878-2962. Age 3 by September 30. The preschool runs Monday to Thursday, 9:00 to 12:00. No tuition, number of places, deadline or ordering rule is posted; the handbook says to call the Main Office for tuition and space rules. How fast spots fill can't be read from posted sources; the site's data shows 19 preschoolers in 2024-25. |
| P1.2 Wiggle room on the September 30 kindergarten cutoff | kindergarten-entry-cutoff 1–2; library: kindergarten-rules facts 1 and 5, district-practices kindergarten-entry-cutoff fact 62 | full | Policy JEB: age 5 before September 30, no early-entrance exception or appeal for a resident child. A later date (December 31) applies only to incoming transfer students. Kindergarten is optional and the compulsory age is 6, so a child may wait a year (library `kindergarten-rules` 1). |
| P1.3 Hours and cost of the before- and after-school program on a Route 31 commute | district-school-day-and-calendar 1–6; day_healthy_kids_mason_prices_2026_27; town-child-care 1; site data: licensed child care | full | Healthy Kids Programs: before school from 7:00 a.m., after school to 6:00 p.m., kindergarten to age 12. From $93 to $193 a month before school and $133 to $282 after school; both programs 4–5 days a week come to $462 a month (derived). Drop-in $20 and $30 a day. Availability and a wait list for Mason are not posted. |
| P5.3 Free or reduced lunch and signing up discreetly | district-meals 2, 3, 5–8; day_meal_prices_2026_27; library: school-meals-eligibility facts 1, 9–11; site data: free and reduced-price meals | full | Yes. An application goes home with every student each fall (2026-27 due October 10, 2026) and can be filed any time. Reduced price: lunch 40 cents; breakfast 30 cents on two pages and "$0.00" on a third. The handbook says a regular meal is provided regardless of balance after written notice (the overview page says accounts with excessive negative balances can become cash-only). 18 of 87 students (20.7%) were eligible in 2026 (site data). Nothing is posted on how meal status is kept private; state law says no student is treated differently (library fact 11). |
| P10.3 Volunteer programs where seniors read with children | district-volunteers-and-partners 1–4; library: school-volunteer-criminal-check-rules (Fitzwilliam, Dublin) | partial | The school welcomes "parents and community members" as volunteers; those meeting students regularly or one-on-one need a fingerprint background check. No reading program for seniors is posted. The Friends Program's Foster Grandparents list Hillsborough County sites in Goffstown, Manchester and Nashua, not Mason, and says it is "always looking for new sites." |
| P11.2 Child care for babies and toddlers near Mason | town-child-care 1–2; day_infant_toddler_centers_near_mason; library: child-care-aware-nh, child-care-scholarship-eligibility; site data: licensed child care | partial | No infant, toddler or preschool program is licensed in Mason. The nearest licensed centers with infant and toddler places: Brookline (16 minutes), Wilton (21), Milford (25–28), Hollis (25–27) (derived). Waitlists and posted rates were not found; the site's data has DHHS availability and listed rates. Massachusetts programs (Townsend, Ashby) are outside the NH data. |
| P11.3 Drop-off and pickup safety on the main road | district-safety-and-security 1–3; district-transportation 2 | partial | The handbook describes the procedure: no supervision before 8:50, bus riders at the back, car riders at the front doors where staff greet them, dismissal from 3:25. No traffic counts, speed limit, crossing guard or drop-off layout were found, so "how safe" is not answerable from sources. |
| P13.3 Early release and workshop days: does care cover the gap? | district-school-day-and-calendar 6–9; day_no_school_weekdays_2026_27 | full | Not at present. Healthy Kids runs on full school days only ("No care on half days, holidays, snow days, or school closures"); its Schools Out program for 2026-27 is "Coming Soon." The calendar lists 5 non-holiday weekdays off during the year and no scheduled early releases; early dismissal is "only in extreme circumstances." The school's Parents' Night Out (December 12, 3 to 8 p.m.) is a one-off. |
| P15.3 After-school library programs at the Mason Public Library | town-library-services 1–3 | partial | The library lists a children's story time, "Tot Time" during the school year, a Tweens Book Club and an annual summer reading program. No after-school schedule is posted; the calendar and hours were not readable. Phone 603-878-3867. |
| P16.1 Carpool network after a missed bus | district-transportation 1–7 | partial | None found. Rules: ride only the assigned bus unless written arrangements are made; one-day changes need a written request in advance; parents may drive their children; be at the stop 5 minutes early. Buses leave the school at 3:30 and first pick up at 8:04–8:05. |
| P16.2 Homework in grades 1 and 2 | district-curriculum-and-assessment 1–2; library: recess-activity-and-homework-rules (Manchester elementary-schools fact 4), research-homework (Weare) | partial | No minutes are posted for any grade. Policy IKB asks each teacher for a written class homework policy; the handbook says assignments "emphasize quality rather than quantity." Healthy Kids offers "homework support." |
| P16.3 Lunch quality and the price of a hot lunch | district-meals 1–4, 7; day_meal_prices_2026_27 | partial | $3.05 for a full-price lunch with milk or juice ($4.50 for adults); December 2026 menu items listed. Whether lunches are "decent" is a judgment the sources can't settle. |
| P18.2 Paper flyers and calling the front office | district-family-communication 1–5 | full | Yes to both: paper copies of forms "can be sent home with your child" on request, monthly menus go home, hard copies of the First Day Packet are still given out, and the front office (603-878-2962) is open 8:00 to 4:00. The school is moving toward Alma and an app. No statement about paper flyers other than forms and menus was found. |
| P18.3 Free summer reading or tutoring in Mason or Milford | town-library-services 2; town-recreation-and-summer 1; library: statewide-online-tutoring (Campton fact 1), Milford student-support-and-choices school-programs-after-grade-6 fact 14 | partial | The Mason Public Library hosts an annual summer reading program (dates and cost not posted). The state's free Tutor.com service covers grades 4 to 12 only. No school-run summer tutoring was found. Milford's library (403) was not read. Healthy Kids' 2026 summer camp is paid ($205 a week). |
| P19.2 Religious or cultural holidays off the standard calendar | district-school-day-and-calendar 7, 11–13; district-meals 11 | partial | The calendar names no religious holiday. The handbook excuses an absence for "observation or celebration of a bona fide religious holiday"; extended absences should be put in writing two weeks ahead. Class parties follow a food rule that names "religious restrictions." No other process for religious or cultural observances is posted. |

## district-preschool: Public Preschool Programs by District

- kind: local
- question_type: local_practice
- description: Whether each district runs a preschool program, where, and any posted tuition.

1. At Mason Elementary School, the Mason Integrated Preschool's posted daily schedule runs from arrival at 8:50 a.m. to dismissal at 12:00 p.m., with a morning meeting, movement, a block labeled "Heggerty," snack, whole group time, centers from 10:15 to 11:10, a read aloud, and recess from 11:20 to 11:55.
   - citation: Mason Elementary School, Preschool (Faculty page)
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462428&type=d&pREC_ID=2731607
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "Mason Integrated Preschool is held Monday through Thursday from 9:00 AM to 12:00 PM"; "8:50-9:15 Arrival & Morning Routine"; "9:35-9:45 Heggerty"; "11:20-11:55 Recess"; "12:00 Dismissal". The page does not explain the term Heggerty. Raw: raw/day/sau89-preschool.txt
2. Mason's 2026-27 student handbook says the integrated preschool has "tuition and space-availability requirements which can be obtained on a case-by-case basis by calling the Main Office" (603-878-2962), and neither the handbook nor the preschool page posts the tuition, the number of places, a deadline or how the 2027-28 wait list is ordered.
   - citation: Mason Elementary School Student Handbook 2026-2027 (revised 8/11/2026), Enrollment and Age of Entrance
   - source: https://drive.google.com/file/d/1mSj-1p22okTr_HBCK14mVY6TyzfTJtec/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook text: "This is an integrated preschool with tuition and space-availability requirements which can be obtained on a case-by-case basis by calling the Main Office." Preschool page: "There is a wait list for the 2027-2028 school year." and tells families to contact the school secretary at (603) 878-2962 to be added. Library district-practices district-preschool fact 67 has the wait list. Raw: raw/day/student-handbook-2026-27.txt (handbook page 12); raw/day/sau89-preschool.txt
3. Mason Elementary's 2026-27 handbook says preschool is open to children who are at least age 3 but will not yet be 5 by September 30, 2026, and the 2026-27 school calendar sets the first day of preschool for Tuesday, September 1, 2026, a day after kindergarten to grade 5 began on Monday, August 31.
   - citation: Mason Elementary School Student Handbook 2026-2027; Mason Elementary School Calendar 2026-2027 (approved 4/20/2026)
   - source: https://drive.google.com/file/d/1og8UdQTH-H2V9MOfj2M7oUGKmDidzNWY/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook text: "Preschool is available to children who are at least age 3 but will not yet be age 5 by September 30th of 2026." Calendar (transcribed from image): "Tuesday, September 1, 2026 - First Day of Pre-School"; "Monday, August 31, 2026 - First day of School Grades K - 5". Raw: raw/day/student-handbook-2026-27.txt; raw/day/school-calendar-2026-27.txt
4. Mason Elementary's registration page uses one set of forms for "Preschool, Kindergarten, Grade 1, Grades 2 – 5": a Student Personal Data Form for all students, a School Health History for new students and a Home Language Survey for all students, and incoming students need a copy of the birth certificate and physical and immunization records.
   - citation: Mason School District, Registration (Enrollment & Accounts)
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462305&type=d&pREC_ID=2731331
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "Registration Forms for Preschool, Kindergarten, Grade 1, Grades 2 – 5"; "For incoming students we will need a copy of: Birth Certificate Physical/Immunization Records". The same page lists kindergarten and grade 1 admission rating forms. Raw: raw/day/sau89-registration.txt
5. At Mason Elementary, a two-hour delay cancels preschool, according to the principal's November 2026 newsletter, which says "If there is a two-hour delay, preschool will be canceled, and school will begin at 11:00 a.m." for the other grades.
   - citation: Mason School District, Principal Newsletter (November 2026)
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462302&type=d&pREC_ID=2764171
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Newsletter text: "If there is a two-hour delay, preschool will be canceled, and school will begin at 11:00 a.m." The handbook gives the delayed arrival as 10:50 a.m. against a regular 8:50 a.m. (see district-transportation 6). Raw: raw/day/sau89-principal-newsletter.txt

## kindergarten-entry-cutoff: Kindergarten Entry Age Cutoff by District

- kind: local
- question_type: local_practice
- description: Each district's birthday cutoff for kindergarten entry (New Hampshire law sets no statewide entry age), from its policy or registration page.

1. In the Mason School District, Policy JEB (Age of Entrance) lets a student enter kindergarten if the student's age "will be five before September 30" of the year of entering school, and lists no early-entrance exception or appeal for a resident child; for incoming transfer students in kindergarten or grade 1 it uses a later date, December 31, or earlier enrollment in the same grade in another community for 10 months or less, and calls the placement "tentative and subject to reassignment by the Superintendent."
   - citation: SAU 89 Policy JEB, Age of Entrance (reading dates 2009, 2014, 2017)
   - source: https://4.files.edl.io/7bdf/03/02/26/175044-b9d9eafb-5652-4c19-a98c-c37a0354540e.pdf
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: The PDF is a scan, transcribed from image. Text: "A student may enter kindergarten if his/her chronological age will be five before September 30 of the year of entering school." and "In-coming transfer students in Kindergarten or Grade 1 will only be initially admitted if their chronological age will be five or six respectively before December 31 of the year of entering school". The policy's second reading and approval was September 18, 2017. The statement that no early-entrance clause appears is a reading of the policy text; the district's other pages (kindergarten FAQ, registration page, handbook) don't mention one either. Raw: raw/day/policy-JEB-age-of-entrance.txt, raw/day/policy-JEB-age-of-entrance.pdf
2. Mason Elementary's 2026-27 handbook says kindergarten is offered to every Mason child who is at least age 5 by September 30, 2026, that "kindergarten is required to be offered by the school district, but enrollment in the kindergarten is optional," and that a student may enter grade one at age 6 before September 30.
   - citation: Mason Elementary School Student Handbook 2026-2027 (revised 8/11/2026), Enrollment and Age of Entrance
   - source: https://drive.google.com/file/d/1mSj-1p22okTr_HBCK14mVY6TyzfTJtec/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook text: "Kindergarten is offered to all Mason children who are at least age 5 by September 30th of 2026. In New Hampshire, kindergarten is required to be offered by the school district, but enrollment in the kindergarten is optional." and "A student may enter grade one if his/her age will be 6 before September 30th of the year of entering school." The state's compulsory age is 6 (library facts-rules-and-rights `kindergarten-rules` fact 1, and fact 5: no statewide entry age). Raw: raw/day/student-handbook-2026-27.txt (handbook pages 12 and 13)

## district-school-day-and-calendar: School Hours, Care, Calendar and Absences

- kind: local
- question_type: local_practice
- description: School hours, before- and after-school care, the school calendar and vacations, and attendance and absence rules

1. Mason Elementary's contact page lists drop-off beginning at 8:50 a.m., dismissal beginning at 3:25 p.m., students arriving after 9:10 a.m. as tardy, and front office hours of Monday to Friday, 8:00 a.m. to 4:00 p.m.; absences are reported by calling the front office at 603-878-2962, and the handbook asks for the call before 8:50 a.m.
   - citation: Mason School District, Contact Information & Hours; Student Handbook 2026-2027, Student Attendance
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462301&type=d&pREC_ID=2731321
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "Drop-Off Begins: 8:50 AM"; "Dismissal Begins: 3:25 PM"; "Students arriving after 9:10 AM are considered tardy."; "Monday–Friday: 8:00 AM – 4:00 PM". Handbook: "Parents must call the school to report an absence before 8:50 a.m. on the morning of the absence." The school's closings page gives a 9:00 a.m. regular start time (see district-transportation 6). Raw: raw/day/sau89-contact-hours.txt; raw/day/student-handbook-2026-27.txt (handbook page 10)
2. Before- and after-school care at Mason Elementary is run by Healthy Kids Programs, a company whose main office is in Fishkill, New York, and not by the district: its before-school program starts at 7:00 a.m. and runs until school starts, its after-school program runs from dismissal until 6:00 p.m., and both serve children from kindergarten to age 12 with flexible schedules and drop-in days.
   - citation: Mason School District, Before & After School Program; Healthy Kids Programs, Mason Elementary School page
   - source: https://www.healthykidsprograms.com/program/mason
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: District page: "Healthy Kids Programs provides safe, reliable before- and after-school care for children in kindergarten through age 12, conveniently located at Mason Elementary School." Company page: "Hours: 7:00am-School Start"; "Hours: Dismissal-6:00pm"; "Ages Served: K-12 years". The state's child care data lists the program (license CCCB-35339) for ages 4½ to 12 and accepting the NH Child Care Scholarship (site data). Raw: raw/day/sau89-before-after-school.txt; raw/day/healthykids-mason-page.txt
3. Healthy Kids Programs' 2026-27 prices at Mason are, per month, $193 for before school 4 or 5 days a week, $148 for 2 or 3 days and $93 for 1 day, with drop-in at $20 a day, and $282 for after school 4 or 5 days, $215 for 2 or 3 days and $133 for 1 day, with drop-in at $30 a day (table day_healthy_kids_mason_prices_2026_27).
   - citation: Healthy Kids Programs, Mason Elementary School page, pricing for the 2026-27 school year
   - source: https://www.healthykidsprograms.com/program/mason
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "4/5 Days per week: $193 per month"; "Drop In: $20 per day"; "4/5 Days per week: $282 per month"; "Drop In: $30 per day". See table day_healthy_kids_mason_prices_2026_27. Raw: raw/day/healthykids-mason-page.txt
4. Healthy Kids Programs adds a $100 registration fee per child for 2026-27 (charged for at most two children per family), takes $13 a month off for a child in both programs 4 or 5 days a week, gives a 10% sibling discount on tuition, charges $10 to change a schedule and 3% plus $0.30 on card payments, and bills on the 15th for the next month on a prepaid, non-refundable basis.
   - citation: Healthy Kids Programs, Mason Elementary School page
   - source: https://www.healthykidsprograms.com/program/mason
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "$100 per child"; "Fees are per child (maximum charged for two children per family)."; "Families enrolled in both Before and After School (4–5 days/week) receive a $13 monthly discount."; "We offer a 10% sibling discount per child on tuition."; "$10 Schedule Change Fee"; "Payments are due on the 15th of each month for the following month's tuition"; "We operate on a prepaid, non-refundable tuition model". The company's savings page says it accepts "state childcare assistance programs and Child Care Aware at many of our locations" (not specific to Mason). Raw: raw/day/healthykids-mason-page.txt; raw/day/healthykids-how-to-save.txt
5. For one child using both programs 4 or 5 days a week, the posted 2026-27 prices add up to $462 a month ($193 plus $282, less the $13 bundle discount), before the $100 registration fee, any sibling discount and card fees; after school alone 4 or 5 days a week is $282 a month (derived).
   - citation: Healthy Kids Programs, Mason Elementary School page (derived from the posted prices)
   - source: https://www.healthykidsprograms.com/program/mason
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: **Derived:** $193 + $282 - $13 = $462 per month. The page says tuition "are based on a full-year price that takes into consideration Holidays, school breaks and no school days," so the monthly price is for each billed month, and the number of billed months isn't stated. Raw: raw/day/healthykids-mason-page.txt
6. Healthy Kids Programs at Mason does not run on half days, holidays, snow days or school closures, and its separate "Schools Out" program for days when school is closed is listed as "Coming Soon" for 2026-27 with "No Schools Out Program available at this time."
   - citation: Healthy Kids Programs, Mason Elementary School page; Before and After School Programs page
   - source: https://www.healthykidsprograms.com/program/mason
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "Regular school days only. Closed on holidays, snow days, & school closures."; "Full school days only. No care on half days, holidays, snow days, or school closures."; "2026-27 Coming Soon!"; "No Schools Out Program available at this time". Company FAQ: "Our Before & After School program follows your school district’s calendar. If school is closed for a holiday, weather, or another reason, the program will also be closed." Raw: raw/day/healthykids-mason-page.txt; raw/day/healthykids-before-after-programs.txt
7. Mason Elementary's 2026-27 calendar (approved April 20, 2026) starts school for grades K–5 on August 31, 2026, holds Open House on September 17, 2026, and ends on June 16, 2027, with the days off listed in the table day_no_school_weekdays_2026_27, and says it is subject to change for dangerous traveling conditions or emergencies.
   - citation: Mason Elementary School Calendar, 2026-2027 School Year (approved 4/20/2026)
   - source: https://drive.google.com/file/d/1og8UdQTH-H2V9MOfj2M7oUGKmDidzNWY/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: The calendar is a graphic; read from the page image (transcribed from image). Text: "Wednesday, June 16, 2027 - Last day of School"; "This calendar is subject to changes authorized by your School Board, Department of Education, or when school is closed because of dangerous traveling conditions or emergencies." Raw: raw/day/school-calendar-2026-27.txt, raw/day/school-calendar-2026-27.pdf
8. Mason Elementary's 2026-27 calendar has 5 weekdays off during the school year that are not holidays or vacation weeks (September 8 for the state primary, teacher workshop days on October 9, November 3 and March 9, and November 24 for parent-teacher conferences) and lists no scheduled early-release or half days (derived reading of the calendar).
   - citation: Mason Elementary School Calendar, 2026-2027 School Year
   - source: https://drive.google.com/file/d/1og8UdQTH-H2V9MOfj2M7oUGKmDidzNWY/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: **Derived** from the calendar key (see table day_no_school_weekdays_2026_27): counted as September 8, October 9, November 3, November 24 and March 9. August 26–27 are also workshop days, before students return. Calendar text (transcribed from image): "Friday, October 9, 2026 - Teacher Workshop Day"; "Tuesday, November 24, 2026 - No School - Parent Teacher Conferences". The October 29 school message adds that on Tuesday, November 3 the multi-purpose room is used for Election Day voting. Raw: raw/day/school-calendar-2026-27.txt; raw/day/sau89-mustang-message-2026-10-29.txt
9. Mason Elementary's handbook says an early dismissal, sent home by automatic notice, is "considered only in extreme circumstances because of child care issues," asks families to arrange a plan with child care providers, friends or neighbors and share it with the office, and the school's First Day Packet includes an "Early Dismissal Information Form."
   - citation: Mason Elementary School Student Handbook 2026-2027, Early Release; Mason School District, Forms & Resources
   - source: https://drive.google.com/file/d/1mSj-1p22okTr_HBCK14mVY6TyzfTJtec/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook text: "Early dismissals are considered only in extreme circumstances because of child care issues. Even though early dismissal is rare, parents/guardians must plan for this event." Closings page: "Because early dismissals can create child care challenges, they are declared only when absolutely necessary." Raw: raw/day/student-handbook-2026-27.txt (handbook pages 9 and 10); raw/day/sau89-schedule-changes-closings.txt; raw/day/sau89-forms-resources.txt
10. Mason Elementary's principal and school nurse plan a "Parents' Night Out" on Saturday, December 12, 2026, from 3:00 p.m. to 8:00 p.m., when the school will entertain children so parents can have an evening out, with sign-up details to come.
   - citation: Mason School District, Principal Newsletter (September 2026)
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462302&type=d&pREC_ID=2764171
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Newsletter text: "Saturday, December 12, from 3:00 PM to 8:00 PM"; "We will take care of entertaining your kiddos so you can enjoy an evening out." and "More details and sign-up information will be sent out as the date gets closer." The newsletter says the principal and nurse host it "again this year"; no price or age range is stated. Raw: raw/day/sau89-principal-newsletter.txt
11. Mason Elementary's handbook lists "Observation or celebration of a bona fide religious holiday" among the excused absences, lets the principal ask for documentation, and asks parents planning a long absence for a reason other than illness or injury to tell the principal and teacher in writing, if possible two weeks ahead; work missed on a family trip is given on return.
   - citation: Mason Elementary School Student Handbook 2026-2027, Excused Absences
   - source: https://drive.google.com/file/d/1mSj-1p22okTr_HBCK14mVY6TyzfTJtec/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook text: "Observation or celebration of a bona fide religious holiday"; "must put their intent in writing to the principal and classroom teacher, if possible, two weeks prior to the absence."; "missed work will be given upon the student’s return to school". Raw: raw/day/student-handbook-2026-27.txt (handbook page 11)
12. Mason Elementary's 2026-27 calendar names these days off: Labor Day, Columbus Day, Veterans Day, a Thanksgiving recess (November 25–27), a holiday recess (December 23 to January 1), Martin Luther King Day, a winter recess (February 22–26), a spring recess (April 26–30) and Memorial Day; it names no religious holiday.
   - citation: Mason Elementary School Calendar, 2026-2027 School Year
   - source: https://drive.google.com/file/d/1og8UdQTH-H2V9MOfj2M7oUGKmDidzNWY/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Calendar (transcribed from image): "December 23, 2026-Jan 1, 2027 - Holiday Recess"; "November 25-27, 2026 - Thanksgiving Recess"; "February 22 - 26, 2027 - Winter Recess"; "April 26 -30, 2027 - Spring Recess". The page names no process for requesting time off for religious or cultural observances beyond the excused-absence rule. Raw: raw/day/school-calendar-2026-27.txt
13. Mason Elementary holds school-wide celebrations through the Mason School Club (a Fall Festival, a Halloween Parade, a Holiday Craft Fair and Spirit Week); its October 2026 message set a costume rule (costumes after lunch and recess) and the principal's November newsletter told families that anyone needing extra help in the holiday season could contact her, with conversations "kept confidential."
   - citation: Mason School Club, About Us; Mason School District, Mustang Message (October 29, 2026) and Principal Newsletter (November 2026)
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462355&type=d&pREC_ID=2731514
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Club page: "The Mason School Club organizes and funds events such as: Open House Bake Sale Family Night Out Fall Festival Halloween Parade Holiday Craft Fair School Dance Transportation to Field Trips Staff Appreciation Week Spirit Week". Newsletter: "if anyone is in need of a little extra help this holiday season, please don't hesitate to reach out to me. We want to make sure all of our kiddos have what they need to enjoy a happy and special holiday season. Please know that any conversations will be kept confidential." Mustang Message: "Do not wear full costumes to school in the morning". Raw: raw/day/sau89-school-club-about.txt; raw/day/sau89-principal-newsletter.txt; raw/day/sau89-mustang-message-2026-10-29.txt
14. Healthy Kids Programs' 2026-27 enrollment listing for Mason (13 Darling Hill Road) says its session runs from August 31, 2026 to June 16, 2027, that subsidized care is accepted (documentation of eligibility is required, with a subsidy specialist named for questions), gives license number 35339, prices before and/or after school care at $93 to $475 a month, and says families enroll each child through the Playground app and pay an application fee, with tuition drafted on the 15th for the next month.
   - citation: Healthy Kids Program 2026-2027, Mason, NH, Playground enrollment listing
   - source: https://app.tryplayground.com/listings/yUofGLDO4jFXZdXZhd4V
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Listing text: "Session Dates | Aug 31, 2026 – Jun 16, 2027 | Subsidized Care | Accepted | Licensing | License Number | 35339"; "If you receive tuition assistance, documentation confirming eligibility must be provided."; "Before &/or After School Care | $93.00 - $475.00 | /month"; "tuition is automatically drafted on the 15th of each month for the upcoming month's care." The $475 top of the range is not explained on the part of the listing read (the company page's prices are in facts 3 and 4); the listing shows no wait list, number of places or current availability. It resolves the earlier gap on whether the program takes subsidized care at Mason: it says yes, but whether it accepts the NH Child Care Scholarship by name is not stated. Read in Chrome on December 5, 2026 (the app loads by script and was not fetched earlier). Raw: raw/browser/healthykids-mason-playground-listing.txt
15. Mason's attendance policy JH (second reading and approval September 16, 2019) lists seven excused reasons (illness, accident recovery, court, medical and dental appointments, a death in the immediate family, a religious holiday and other good cause the principal accepts), requires a call to the school for an illness and a written note for other absences, defines habitual truancy as ten half-days of unexcused absence in a school year, and has the principal send the parent a letter and ask for a meeting to make a plan.
   - citation: Mason School District Policy JH, Attendance, Absenteeism and Truancy (revised August 19, 2019; approved September 16, 2019)
   - source: https://4.files.edl.io/55db/03/02/26/175042-27de9ff9-0f4c-45f4-afd6-39226cb3e72d.pdf
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Policy text (transcribed from the page image): "Ten half-days of unexcused absence during a school year constitutes habitual truancy."; "In the event of an illness, parents must call the school and inform the District of the student's illness and absence."; "A half-day absence is defined as a student missing more than two hours of instructional time and less than three and one-half hours of instructional time."; the intervention includes "Involves the parents in the development of a plan designed to reduce the truancy". The excused reasons match the handbook list in fact 11. Read in Chrome on December 5, 2026 (scanned PDF on the SAU 89 policy list). Raw: raw/browser/sau89-policy-JH-attendance-absenteeism-truancy.txt
16. Mason's school-year policy IC says days the schools close for an emergency will be made up at the end of the school year or during recess periods, as the Board approves on the superintendent's recommendation, and its calendar policy ICA says the calendar will be coordinated with the tuitioning district "to the extent possible"; neither policy names remote learning days or says what happens when Mason and Milford calendars differ.
   - citation: Mason School District Policies IC, School Year and ICA, School Calendar (reviewed August 20, 2018)
   - source: https://4.files.edl.io/8a4e/03/02/26/174521-6ef44b08-f029-489b-a4d5-dc1ef57eb7eb.pdf
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: IC (transcribed from the page image): "Any days that the schools are closed for emergency reasons will be made up at the end of the school year or during recess periods, as approved by the Board upon the Superintendent's recommendation." ICA: "To the extent possible, the calendar will be coordinated with the tuitioning district." The policies offer two options for the school year (a minimum of 190 days with 180 instructional days, or 180 days with 990 hours at middle and high schools and 945 at elementary) and do not say which one the Board uses; the 2026-27 calendar is in fact 7. Milford's closing rules for Mason students are in the Milford file. Read in Chrome on December 5, 2026 (scanned PDFs on the SAU 89 policy list). Raw: raw/browser/sau89-policy-IC-school-year.txt; raw/browser/sau89-policy-ICA-school-calendar.txt
17. At the August 24, 2026 School Board meeting Mason's superintendent reported that Healthy Kids Programs, the before- and after-school provider at the school, had a new director and 16 children participating.
   - citation: Mason School District, Regular Scheduled Meeting minutes, August 24, 2026 (Superintendent/Principal's Report)
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462512&type=d&pREC_ID=2731826
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Minutes (transcribed from the page image): "Healthy Kids - before and after school program - new Director - 16 kids participating." The figure is from a week before school opened on August 31 (fact 7), so it is a sign-up count, not attendance; no wait list or capacity is stated, and the minutes do not say how many of the 16 use before school and how many after school. Read in Chrome on December 5, 2026. Raw: raw/browser/sau89-board-minutes-2026-08-24.txt

## district-meals: School Meals, Prices and Applications

- kind: local
- question_type: local_practice
- description: School meals: what is served, prices, free and reduced-price applications, meal charges, summer meals, food service providers and local food

1. Mason Elementary serves a hot entrée each day, two alternate sandwich or entrée salad choices and fruit and yogurt parfaits, and sends menus home monthly and posts them on the school website.
   - citation: Mason School District, Food Services, Overview & Guidelines
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462432&type=d&pREC_ID=2731629
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "Mason Elementary School offers a premium quality hot entree daily, as well as two alternate sandwich and/or entree salad choices, and fruit and yogurt parfaits. Menus will be sent home monthly and will be posted on the school website." Raw: raw/day/sau89-food-service-overview.txt
2. At Mason Elementary in 2026-27, a full-price student lunch costs $3.05 and a full-price breakfast $2.00 (each with milk or juice), a reduced-price lunch costs 40 cents, adult lunch is $4.50, and milk or juice bought separately is $0.50 (table day_meal_prices_2026_27).
   - citation: Mason Elementary School Student Handbook 2026-2027, Food Service Program; Mason School District, Food Services, Overview & Guidelines
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462432&type=d&pREC_ID=2731629
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook: "Full price student lunch $3.05 (Includes Milk or Juice)"; the December 2026 menu says "LUNCH PRICE $3.05". Reduced-price lunch is 40 cents on every page; the federal limit for reduced-price lunch is 40 cents (library school-meals-eligibility fact 10). Raw: raw/day/student-handbook-2026-27.txt (handbook page 23); raw/day/sau89-food-service-overview.txt; raw/day/lunch-menu-2026-12.txt
3. Mason's pages disagree on the reduced-price breakfast price: the food service overview and the 2026-27 handbook say $0.30, while the Free & Reduced Meals page says "Reduced breakfast is $0.00 daily and lunches are $.40 daily."
   - citation: Mason School District, Free & Reduced Meals; Food Services, Overview & Guidelines; Student Handbook 2026-2027
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462432&type=d&pREC_ID=2731637
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Free & Reduced Meals page text: "Reduced breakfast is $0.00 daily and lunches are $.40 daily." Handbook: "Reduced breakfast is $.30 daily and lunches are $.40 daily." The overview page lists "Reduced student breakfast $0.30". The federal ceiling for a reduced-price breakfast is 30 cents (library school-meals-eligibility fact 10). The school office can confirm which price applies. Raw: raw/day/sau89-free-reduced-meals.txt; raw/day/student-handbook-2026-27.txt; raw/day/sau89-food-service-overview.txt
4. Mason Elementary's December 2026 lunch menu lists items such as hamburgers or cheeseburgers, macaroni and cheese, stuffed crust pizza, a BBQ chicken sandwich, popcorn chicken with mashed potatoes, grilled cheese with tomato soup, a chicken and cheese quesadilla with quinoa black bean salad, turkey pot pie with roasted butternut squash and meatballs, each with fruit and milk, plus daily alternates of a peanut butter and jelly sandwich with a cheese stick, or a turkey and cheese or ham and cheese sandwich, served with vegetables, fruit and milk.
   - citation: Mason Elementary School, December 2026 Lunch Menu
   - source: https://4.files.edl.io/9762/11/30/26/144612-343c4323-3a88-4930-a318-3428a488f5cf.pdf
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Menu text: "DAILY ALTERNATE CHOICES:SERVED W/VEGGIES, FRUIT & MILK"; "PB& J SANDWICH W/ CHEESESTICK"; "TURKEY POT PIE"; "CHICKEN & CHEEESE QUESADILLA"; "LUNCH PRICE $3.05 REDUCED PRICE 40¢". Item order on the menu does not show which day each is served. No nutrition figures are posted. Raw: raw/day/lunch-menu-2026-12.txt, raw/day/lunch-menu-2026-12.pdf
5. Mason Elementary sends every student home with a free and reduced-price meal application at the start of the school year (due October 10, 2026), asks for every child and every household member's income on one form per household, says an incomplete form delays approval, requires families to report changes in income or household size, and lets families reapply at any time.
   - citation: Mason School District, Free & Reduced Meals; Student Handbook 2026-2027, Free and Reduced Meals Program
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462432&type=d&pREC_ID=2731637
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "All students are sent home with an application for the Free and Reduced Meal Program at the beginning of the school year."; "You can reapply to the Lunch Program at any time during the year."; handbook: "which are due by October 10, 2026". The page links the 2026-27 application, its instructions and the USDA income guidelines as PDFs; the posted application is a paper form. In the site's data, 18 of 87 Mason students (20.7%) were meal-eligible in 2026. Raw: raw/day/sau89-free-reduced-meals.txt; raw/day/student-handbook-2026-27.txt (handbook page 24)
6. Mason's Policy EFC says parents who believe their children are eligible for free or reduced-price lunch may contact the building principal for a determination and may appeal a negative determination to the Board and the Superintendent.
   - citation: SAU 89 Policy EFC, Free and Reduced-Price Lunch
   - source: https://4.files.edl.io/b61d/03/02/26/173733-396c0148-2d27-4c38-ba21-6d3d1d1fbcc3.pdf
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: The PDF is a scan, transcribed from image. Text: "Parents who believe their children are eligible may contact the building principal and a determination will be made relative to their eligibility. Parents may appeal a negative determination to the Board and the Superintendent." Last reviewed March 14, 2016. Raw: raw/day/policy-EFC-free-reduced-lunch.txt, raw/day/policy-EFC-free-reduced-lunch.pdf
7. Mason Elementary's food service director wrote in a welcome letter that free school meals offered during COVID "has expired," that families are encouraged to apply for free or reduced meals and may do so at any time during the school year, and that the director had worked 14 years in school nutrition in the Hollis Brookline School District.
   - citation: Mason School District, Welcome Letter from the Food Service Director (posted with Free & Reduced Meals)
   - source: https://4.files.edl.io/94a1/02/20/26/222443-32971361-586a-4677-9a2a-d59aad7c2781.pdf
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Letter text: "During COVID schools were able to offer free school meals, however this option has expired. Families are encouraged to apply for free or reduced meals and may do so at any time during the school year." and "School Nutrition for the past 14 years in the Hollis Brookline School District". The letter is undated on the page; the file name shows a February 2026 upload. Raw: raw/day/chef-welcome-letter.txt, raw/day/chef-welcome-letter.pdf
8. Mason's school district has a "no credit policy" for meals: a student who forgets money or a lunch is given a meal charged to the account, a letter goes home, the handbook says a regular meal is provided to every student regardless of balance after written notice, and the overview page adds that excessive negative balances can turn the account off and list the child as cash-only.
   - citation: Mason School District, Food Services, Overview & Guidelines; Student Handbook 2026-2027, Meal Charging Policy
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462432&type=d&pREC_ID=2731629
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "There is a no credit policy in the Mason School District."; "Excessive negative balances will result in the account being turned off and your child listed as a cash-only student." Handbook: "a regular meal will be provided to all students regardless of their account balance at the time of service." The two texts are not reconciled on the pages. The posted "EFD – Meal Charge Policy" PDF is a scan and was not transcribed. Raw: raw/day/sau89-food-service-overview.txt; raw/day/student-handbook-2026-27.txt (handbook page 23)
9. Mason Elementary prefers payment by check made out to the Mason School District, also accepts cash, and offers online payment through EZSchoolPay, which charges a $3.00 processing fee for each transaction; money is due on Mondays, and families may prepay two, three or four weeks ahead.
   - citation: Mason School District, Food Services, Overview & Guidelines and EZPay (Online Meal Payments)
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462432&type=d&pREC_ID=2731636
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: EZPay page text: "There is a processing fee of $3.00 for each transaction." Overview: "Parents are encouraged to send checks, as this is our preferred payment." Handbook: "Cash will also be accepted." Raw: raw/day/sau89-ezpay.txt; raw/day/sau89-food-service-overview.txt; raw/day/student-handbook-2026-27.txt
10. At Mason Elementary, a family whose child has a food allergy or special need is asked to tell the school nurse, who forwards what the food service director needs, and students allergic to milk or who don't care for milk may make special arrangements with the chef.
   - citation: Mason School District, Food Services, Overview & Guidelines
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462432&type=d&pREC_ID=2731629
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "If your student has an allergy or special need when it comes to food, please contact the school nurse and have her forward any pertinent information to the food service director." and "Students allergic to milk or who do not care for milk may make special arrangements with the chef." Raw: raw/day/sau89-food-service-overview.txt
11. Mason Elementary's handbook prohibits food for birthday celebrations (food brought in is sent home), limits classroom party food to one sweet treat with store-labeled items and asks planners to share the food list with the teacher 48 hours ahead, giving as reasons allergies and "dietary and religious restrictions" that keep some students out of food celebrations.
   - citation: Mason Elementary School Student Handbook 2026-2027, School Wellness and Food for Birthday Celebrations
   - source: https://drive.google.com/file/d/1mSj-1p22okTr_HBCK14mVY6TyzfTJtec/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook text: "Food for Birthday celebrations is strictly prohibited. Any food items brought in will be sent home again."; "dietary allergies or both dietary and religious restrictions that do not allow them to be able to participate in food related celebrations"; "Only one sweet treat, with the rest healthy". Raw: raw/day/student-handbook-2026-27.txt (handbook pages 24 and 25)

## district-family-communication: How Schools Reach Families

- kind: local
- question_type: local_practice
- description: How schools reach families: parent portals, grade tracking, emergency notices, and translation and interpreting

1. Families can phone Mason Elementary's front office at 603-878-2962 (the handbook also lists 603-878-1744 and 603-878-3439), the office is open Monday to Friday from 8:00 a.m. to 4:00 p.m., and the school nurse takes calls from 8:45 a.m. to 3:45 p.m.
   - citation: Mason Elementary School Student Handbook 2026-2027, Purpose and Health Office; Mason School District, Contact Information & Hours
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462301&type=d&pREC_ID=2731321
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook: "Please feel free to call the school at (603) 878-2962, (603) 878-1744, (603) 878-3439 at any time for questions, comments, and concerns."; "Communication with the nurse may be by telephone between 8:45a.m. to 3:45p.m." Contact page: "Monday–Friday: 8:00 AM – 4:00 PM". Raw: raw/day/student-handbook-2026-27.txt; raw/day/sau89-contact-hours.txt
2. Mason Elementary still gives out paper: its Forms & Resources page says "If you prefer paper copies, please call the office and they can be sent home with your child," and its Alma page says hard copies of the First Day Packet are still provided this year while "we plan to gradually phase out paper forms in the future."
   - citation: Mason School District, Forms & Resources; Alma – Parent & Student Portal
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462305&type=d&pREC_ID=2731403
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Forms page: "While we complete our transition to a paperless system, the school forms are offered here for your convenience." and "If you prefer paper copies, please call the office and they can be sent home with your child." Alma page: "We will still provide hard copies of the First Day Packet this year, but we plan to gradually phase out paper forms in the future." Menus are "sent home monthly" (district-meals 1). No statement that event flyers go home on paper was found; the school posts flyers online. Raw: raw/day/sau89-forms-resources.txt; raw/day/sau89-alma.txt
3. Mason Elementary uses the Alma portal for forms, attendance history, report cards, the school calendar, the staff directory and email to teachers, one login covers all of a family's children, and families who don't get the setup email are told to contact the school's administrative assistant.
   - citation: Mason School District, Alma – Parent & Student Portal
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462305&type=d&pREC_ID=2731388
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "You can also email teachers and school staff directly through Alma, so there's no need to search for contact information. If you have more than one student enrolled at our school, you can access each student's information using a single login." Raw: raw/day/sau89-alma.txt
4. Mason Elementary sends delay, closing and early-release notices as an Alma automated call, on WBZ-TV and WMUR-TV, on the SAU 89 website, in the school's new app as push notifications and as a recorded message on 878-2962, 878-1744 and 878-3439 (typically between 6:15 and 7:30 a.m.), and the principal asks families to keep their phone numbers and email addresses current in Alma.
   - citation: Mason School District, School Schedule Changes & Closings; Principal Newsletter (November 2026)
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462301&type=d&pREC_ID=2731322
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Closings page: "A recorded telephone message will be available on 878-2962, 878-1744, and 878-3439. This will typically be in place between 6:15 a.m. and 7:30 a.m."; "It is essential that the school has current phone numbers for parents and emergency contacts that can be reached during school hours." Newsletter: "Notifications will be sent through Alma, and now that we have the app, we will also send out push notifications." Raw: raw/day/sau89-schedule-changes-closings.txt; raw/day/sau89-principal-newsletter.txt
5. Mason Elementary's handbook asks parents with a concern to talk first with the classroom teacher at a time least disruptive to teaching, then with the principal/superintendent if not satisfied, and then with the chairman of the School Board.
   - citation: Mason Elementary School Student Handbook 2026-2027, Communication Procedure
   - source: https://drive.google.com/file/d/1mSj-1p22okTr_HBCK14mVY6TyzfTJtec/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook text: "Discuss the concern as soon as possible with the classroom teacher." and "Should the parent/guardian or teacher involved remain dissatisfied with the outcome, they may contact the Chairman of the School Board." Raw: raw/day/student-handbook-2026-27.txt (handbook page 14)

## district-transportation: School Buses, Routes and Storm Closings

- kind: local
- question_type: local_practice
- description: Bus service: who runs it, routes and times, eligibility, late and activity buses, storm closings and delays, and transport to schools outside the district

1. In 2026-27 Mason Elementary has two bus runs: Bus 1 picks up first at 8:05 a.m. and reaches the school at 8:46 a.m., and Bus 2 picks up first at 8:04 a.m. and reaches the school at 8:52 a.m.; both leave the school at 3:30 p.m., and the last stops are at 4:11 p.m. (Bus 1) and 4:13 p.m. (Bus 2), so the longest rides are about 41 and 48 minutes in the morning (derived; table day_elementary_bus_runs_2026_27).
   - citation: Mason School District, Transportation: Mason Elementary School Morning & Pickup Routes 2026-2027
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462302&type=d&pREC_ID=2731328
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: **Derived:** minutes from the run's first pickup to its arrival at school (morning) and from leaving school to the last stop (afternoon). The sheet lists stops by house number; the saved copy keeps only times and street names. One Bus 2 stop is printed as 8:20 PM and read as a.m. Raw: raw/day/sau89-elementary-bus-routes-2026-27-cleaned.txt. Handbook: "Butler’s Bus Service, Inc Mason & Milford Transportation"
2. Mason Elementary's handbook sets these bus rules: students should be at their stop 5 minutes before the bus is due, the district's responsibility "begins when the child sets foot on the school bus" and ends when the bus leaves the child's stop, and students ride only the bus they are assigned to unless the parents arrange otherwise in writing.
   - citation: Mason Elementary School Student Handbook 2026-2027, School Bus Rules
   - source: https://drive.google.com/file/d/1mSj-1p22okTr_HBCK14mVY6TyzfTJtec/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook text: "The responsibility of the school district begins when the child sets foot on the school bus. The responsibility ceases at the end of the school day when the school bus leaves the child’s bus stop."; "Students should be at their bus stop 5 minutes before the bus is due."; "Students must ride only the bus to which they have been assigned unless other arrangements have been made by parents in writing." Raw: raw/day/student-handbook-2026-27.txt (handbook page 27)
3. Mason's bus policy EEAB says parents ask in writing for a change in a child's regular bus assignment (approved for a year, half year or quarter if space allows), and that one-day or emergency changes may be authorized case by case by the principal or designee but "must be requested in writing and in advance by the parent/guardian."
   - citation: SAU 89 Policy EEAB, Establishment of School Bus Routes (adopted October 21, 2024)
   - source: https://4.files.edl.io/321c/04/08/26/212246-3ec3e167-97b1-4165-9515-57f6e0364896.pdf
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Policy text: "Emergency situations or one-day changes may be authorized on a case-by-case basis by the Principal or his/her designee. Any such one-time change must be requested in writing and in advance by the parent/guardian." The policy and handbook describe no procedure for a child who misses the bus, and no carpool or ride-sharing network. Raw: raw/day/policy-EEAB-bus-routes.txt, raw/day/policy-EEAB-bus-routes.pdf
4. Mason's bus policy EEAB sets stops so "no student is required to walk more than 1 mile to reach a stop" (up to 1½ miles in areas the district's buses can't reach, with state approval) and gives priority in distance to stops to younger children.
   - citation: SAU 89 Policy EEAB, Establishment of School Bus Routes
   - source: https://4.files.edl.io/321c/04/08/26/212246-3ec3e167-97b1-4165-9515-57f6e0364896.pdf
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Policy text: "Bus stops will be situated so that no student is required to walk more than 1 mile to reach a stop." and "priority in distance to stops will be given to younger children". Raw: raw/day/policy-EEAB-bus-routes.txt
5. Mason Elementary's kindergarten FAQ says each child is assigned to a bus and that "Parents are also welcome to drive their children to school and/or pick up after school."
   - citation: Mason Elementary School, Kindergarten Frequently Asked Questions, 2025-2026
   - source: https://media.edlio.net/ae14b3c3/9a812a73/954805c2/f56c579e71444723ae1ec9e56653e1b7?_=Kindergarten-FAQ-25-26-sy.pdf
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: FAQ text: "Yes, each child will be assigned to a school bus. The bus schedule will be published a week or two prior to school starting. The bus schedule is subject to change based on student enrollment. Parents are also welcome to drive their children to school and/or pick up after school." The latest posted FAQ is for 2025-26. Raw: raw/day/kindergarten-faq-2025-26.txt
6. When Mason Elementary has a two-hour delayed opening, morning bus pickups run two hours later, school begins two hours late (11:00 a.m. instead of 9:00 a.m. on the closings page; 10:50 instead of 8:50 in the handbook), and dismissal and afternoon buses stay on the regular schedule.
   - citation: Mason School District, School Schedule Changes & Closings; Student Handbook 2026-2027, Scheduled Delayed Opening
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462301&type=d&pREC_ID=2731322
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "When Mason Elementary School has a 2-hour delayed opening, school will begin two hours later than the regular start time. Morning bus pick-up times will also be delayed by two hours. Dismissal and afternoon bus schedules will remain unchanged and operate at their regular times." Closings page: "Regular start time: 9:00 a.m. Delayed start time: 11:00 a.m."; handbook table: 8:50 AM regular, 10:50 AM delayed. Mason roads can close school for Milford students when Milford is open (see "For another file"). Raw: raw/day/sau89-schedule-changes-closings.txt; raw/day/student-handbook-2026-27.txt (handbook page 8)
7. Mason Elementary's handbook names Butler's Bus Service, Inc. as the Mason and Milford transportation contractor with the number (603) 715-2415, while the kindergarten FAQ gives Butler Bus Company at 603-213-6401.
   - citation: Mason Elementary School Student Handbook 2026-2027, Personnel; Kindergarten FAQ 2025-2026
   - source: https://drive.google.com/file/d/1mSj-1p22okTr_HBCK14mVY6TyzfTJtec/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook text: "Butler’s Bus Service, Inc Mason & Milford Transportation Phone # (603)715-2415". FAQ: "Butler Bus Company is the bus provider and can be reached at 603-213-6401 with any questions or concerns you have." The two numbers differ; the 2026-27 handbook is newer. Raw: raw/day/student-handbook-2026-27.txt (handbook page 3); raw/day/kindergarten-faq-2025-26.txt

## district-safety-and-security: Building Security, Drills and Emergency Plans

- kind: local
- question_type: local_practice
- description: Building security, visitor rules, drills and emergency plans, and school security grants

1. At Mason Elementary, students may arrive starting at 8:50 a.m. with no supervision before then, bus riders are dropped off and picked up at the back of the school, walkers and car riders are dropped off at the front doors where a staff member greets them, and at dismissal, which begins at 3:25 p.m., walkers and car riders leave by the front door and bus riders by the back door.
   - citation: Mason Elementary School Student Handbook 2026-2027, School Hours
   - source: https://drive.google.com/file/d/1mSj-1p22okTr_HBCK14mVY6TyzfTJtec/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook text: "Students should arrive at school starting at 8:50 am. Supervision of students is not provided before then. Bus riders will be dropped off and picked up at the back of the school."; "Walkers/car riders should be dropped off at the front doors where a staff member will greet them."; "Walkers/car riders will be dismissed out the front door. Bus riders will be dismissed out the back door." The handbook and school pages say nothing about traffic, a crossing guard, a school zone speed limit or a drop-off lane; the school's address is 13 Darling Hill Road. Raw: raw/day/student-handbook-2026-27.txt (handbook page 6)
2. Mason Elementary requires visitors to sign in at the main office and wear a visitor badge, and to turn in the badge and sign out when leaving.
   - citation: Mason Elementary School Student Handbook 2026-2027, Visitors and Volunteers
   - source: https://drive.google.com/file/d/1mSj-1p22okTr_HBCK14mVY6TyzfTJtec/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook text: "Please sign in at the main office and wear a visitor badge while in the building. When leaving please return to the main office, turn in your visitor pass and sign out." Raw: raw/day/student-handbook-2026-27.txt (handbook page 6)
3. Mason Elementary's parent guide to emergency management names the Mason Congregational Church as the school's evacuation site, says the school uses an automated telephone system (School Rush) to notify parents, and tells parents not to call the school, police or fire department or come to the school until notified it is safe.
   - citation: Mason School District, Parent's Guide to Emergency Management
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462390&type=d&pREC_ID=2731595
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "The school's current evacuation site is the Mason Congregational Church."; "DO NOT – call the school, police, fire department or come to the school until you have been notified it is safe to do so." The closings page names Alma as the alert system, so "School Rush" may be an older name. Raw: raw/day/sau89-parents-guide-emergency.txt

## district-volunteers-and-partners: Volunteering, Donating and Partnering With Schools

- kind: local
- question_type: local_practice
- description: How residents, families and community groups can volunteer at, donate to or partner with a district's schools: volunteer rules and background checks, parent groups, gifts, student privacy and community programs (added from the November 13, 2026 towns)

1. Mason's volunteer policy IJOC requires "designated volunteers," meaning anyone who meets daily or regularly with students or one-on-one, to pass a background investigation and criminal records check, and asks every volunteer to fill out an application describing skills, interests and availability, sign a confidentiality agreement, receive orientation and work as an assistant under a school employee's direct supervision.
   - citation: SAU 89 Policy IJOC, Volunteers
   - source: https://4.files.edl.io/17b3/03/02/26/174518-8063d52c-d365-49a2-98e9-ba06a38833ae.pdf
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: The PDF is a scan, transcribed from image (pages 1 and 2). Text: "Designated volunteers will be required to undergo a background investigation and a criminal records check."; "Complete an application form describing their skills, interests and availability."; "Volunteers should only function under direct supervision of a school employee." The state's rule is in library school-volunteer-criminal-check-rules (Fitzwilliam, Dublin). Raw: raw/day/policy-IJOC-volunteers.txt, raw/day/policy-IJOC-volunteers.pdf
2. Mason Elementary's handbook says the school loves its volunteers and encourages "parents and community members" to volunteer, that all volunteers must be fingerprinted with a criminal background check, and that volunteers sign in at the main office and wear a badge.
   - citation: Mason Elementary School Student Handbook 2026-2027, Visitors and Volunteers
   - source: https://drive.google.com/file/d/1mSj-1p22okTr_HBCK14mVY6TyzfTJtec/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook text: "At Mason Elementary School we love our VOLUNTEERS. Our volunteers provide essential support to our school and we encourage parents and community members to become volunteers. All volunteers are required to be fingerprinted with a criminal background check." No reading program for seniors, reading buddies or volunteer coordinator is named on the school's pages. Raw: raw/day/student-handbook-2026-27.txt (handbook page 6)
3. The Mason School Club is a volunteer-run non-profit that supports Mason Elementary; it meets on the first Thursday of each month in the school's multipurpose room, welcomes "all parents and guardians as well as teachers and staff," and pays for events and for transportation to field trips (its 2026-27 meetings run September 3 through June 3).
   - citation: Mason School Club, About Us and Meetings & Minutes
   - source: https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462355&type=d&pREC_ID=2731514
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Page text: "The Mason School Club is a volunteer run, non-profit organization dedicated to the enhancement and support of the educational experience at Mason Elementary School."; "The Mason School Club holds its meeting on the first Thursday of every month."; "We welcome all parents and guardians as well as teachers and staff to attend any of these meetings." The About page gives 2:30 pm and the Meetings & Minutes page gives 2:00 pm. The principal's September newsletter says the club paid the bus fee and $3.00 a student for the October 8 field trip. The club's officers' names were removed from the saved copy. Raw: raw/day/sau89-school-club-about.txt; raw/day/sau89-school-club-meetings.txt; raw/day/sau89-principal-newsletter.txt
4. The Friends Program's Foster Grandparent program, which places income-eligible volunteers over 55 in schools to read with and tutor children, lists its Hillsborough County sites as Goffstown, Manchester and Nashua, so neither Mason nor Milford appears, and it says it is "always looking for new sites."
   - citation: The Friends Program, Positive Educational Outcomes (Foster Grandparent Program)
   - source: https://www.friendsprogram.org/positive-educational-outcomes
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: town Mason
   - note: Page text: "Foster Grandparent volunteers are adults over 55 who serve between 5 and 40 hours each week at a school, child care or after-school program."; "Goffstown • Manchester • Nashua"; "We are always looking for new sites." A school or child care site writes to fgp@friendsprogram.org; the program office is in Concord (603-228-1193). Concord's file (town/Concord/families-and-support.md, district-volunteers-and-partners 10) describes the program. Raw: raw/day/friends-program-foster-grandparents.txt

## district-curriculum-and-assessment: Curriculum, Reading Instruction and Local Tests

- kind: local
- question_type: local_practice
- description: The curriculum programs a district uses (math, reading, science), how reading is taught and supported, its local tests, and how teachers fit local content into lessons

1. Mason's homework policy IKB (adopted September 18, 2018, revised August 18, 2025) sets no number of minutes by grade; it says homework must be "planned and organized," should be an application of classroom work, should be returned in a timely way and should not be assigned as discipline, and requires each teacher to give students and parents a written class homework policy before assigning any.
   - citation: Mason School District Policy IKB, Homework
   - source: https://media.edlio.net/ae14b3c3/dc1d9b95/fe71a103/8933e8f83c38406c8b2d009d4473728e?_=Policy-IKB-Homework.pdf
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: The PDF is a scan, transcribed from image. Text: "Homework should be an application or adaptation of a classroom experience, and should not be assigned for disciplinary purposes."; "must be planned and organized, must be viewed as purposeful to the students". The policy history gives the second reading as September 17, 2018. The state rule requiring a homework policy is in library recess-activity-and-homework-rules (Manchester elementary-schools fact 4). Raw: raw/day/policy-IKB-homework.txt, raw/day/policy-IKB-homework.pdf
2. Mason Elementary's handbook says its homework assignments should "emphasize quality rather than quantity" and be "reasonable in length," that each classroom teacher gives students an individual homework policy at the start of the school year, and it lists nine things parents are asked to do, such as setting a regular study time and a quiet area, without naming a grade-by-grade amount.
   - citation: Mason Elementary School Student Handbook 2026-2027, Homework Policy and Parent Homework Expectations
   - source: https://drive.google.com/file/d/1mSj-1p22okTr_HBCK14mVY6TyzfTJtec/view?usp=sharing
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: district Mason
   - note: Handbook text: "Meaningful homework assignments are those that emphasize quality rather than quantity and that are reasonable in length, appropriate for the learner, and purposeful in nature."; "Each classroom teacher will provide students with their individual homework policy at the start of the school year and if any changes to the policy are made during the school year." The first- and second-grade teacher pages on the SAU 89 site post no homework policy. Research on homework amounts is in library research-homework (Weare). Raw: raw/day/student-handbook-2026-27.txt (handbook pages 14 to 16)

## town-child-care: Child Care and Preschool Near a Town

- kind: local
- question_type: help
- description: Child care for a town beyond the site's child care data: where the nearest licensed programs are, drive times, Head Start, costs programs post, waitlists and local child care efforts

1. In the state's Child Care Search data the only licensed program in Mason is Healthy Kids at the school, for school-age children, so no infant, toddler or preschool program is licensed in the town; the nearest licensed group centers that list infant and toddler places are in Brookline (about 6.3 to 6.5 road miles, 16 minutes from Mason Elementary), Wilton (11.0 miles, 21 minutes), Milford (12.0 to 14.4 miles, 25 to 28 minutes) and Hollis (11.0 to 11.4 miles, 25 to 27 minutes) (derived; table day_infant_toddler_centers_near_mason).
   - citation: NH DHHS Child Care Search data as loaded in the site's database (queried 2026-12-05); OSRM driving routes
   - source: https://new-hampshire.my.site.com/nhccis/NH_ChildCareSearch
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: town Mason
   - note: **Derived:** road miles and driving minutes from Mason Elementary (13 Darling Hill Road) to each center, from the public OSRM demo router with no traffic, using coordinates in the site's database; Scribbles Early Learning Center's coordinates are rounded, so its time is approximate. Family child care homes are left out. Massachusetts programs (Townsend, Ashby, Pepperell) are not in the NH data. Posted waitlists, openings and tuition were not found on provider pages; the site's data holds DHHS availability and listed rates. Raw: raw/day/child-care-centers-drive-times-from-mason-elementary.csv, raw/day/child-care-centers-drive-times-README.txt, raw/day/osrm/
2. The nearest Head Start in the state's data is CAPHR Head Start Milford at 80 Heron Pond Road in Milford, licensed for children 33 to 72 months old, about 14.3 road miles and 30 minutes by car from Mason Elementary (derived).
   - citation: NH DHHS Child Care Search data as loaded in the site's database (queried 2026-12-05); OSRM driving route
   - source: https://new-hampshire.my.site.com/nhccis/NH_ChildCareSearch
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: town Mason
   - note: **Derived** distance and time (OSRM, no traffic). Head Start's own eligibility and cost are in library head-start-eligibility and head-start-where-to-find; no Mason- or Milford-specific Head Start enrollment terms were gathered here. Raw: raw/day/child-care-centers-drive-times-from-mason-elementary.csv, raw/day/osrm/caphr-head-start-milford.json

## town-library-services: Public Library Services: Hours, Study Rooms and Online Learning

- kind: local
- question_type: help
- description: A town's public library services for students and adults: hours, study rooms, who may get a card, online learning and classes (added from the Nashua research)

1. The Mason Public Library is at 16 Darling Hill Road in the Mann House in the center of Mason, shares the building with the Town Clerk and Selectmen's office, is fully accessible, gives out a free library card at the desk, offers free Wi-Fi, curbside pickup, Libby e-books and inter-library loan, and can be reached at 603-878-3867 or library@masonnh.us.
   - citation: Mason Public Library, Home
   - source: https://masonpubliclibrary.org/
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: town Mason
   - note: Page text: "Our library is located at 16 Darling Hill Road Mason, NH 03048"; "It's free and easy to do. Sign up with the librarian and get your card number."; "Yes, the library offers free Wi-Fi to all patrons."; "Located in the center of Mason, at the Mann House, the Mason Public Library shares a beautiful historical building with the Town Clerk and Selectmen's office." The site's hours load by script and were not readable. Raw: raw/day/masonpubliclibrary-home.txt, raw/day/masonpubliclibrary-home.html
2. The Mason Public Library says it hosts a children's summer reading program, children's story time, book clubs and community programs, and its About page lists "Tot Time" during the school year, a Tweens Book Club, an annual Summer Reading Program, story walks, scavenger hunts, author visits and seasonal activities to pick up in its entrance way, with no after-school children's program or schedule posted.
   - citation: Mason Public Library, Home and About
   - source: https://masonpubliclibrary.org/about
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: town Mason
   - note: Home page: "We host a variety of events including a children's summer reading program, community programming, book clubs, and children's story time." About page: "We host an annual Summer Reading Program, the Mason Greening and wreath making for the winter holidays"; The About page also says the entrance way is open daily for pick-up seasonal activities and crafts. The events calendar loads by script and was not readable, so dates, ages and any after-school times are unknown. Raw: raw/day/masonpubliclibrary-about.txt; raw/day/masonpubliclibrary-home.txt; raw/day/masonpubliclibrary-calendar.txt
3. The Mason Public Library says it "continue[s] to serve as the Mason Elementary School library," and the school's kindergarten FAQ says kindergartners "visit the Mason Town Library once a week."
   - citation: Mason Public Library, About; Mason Elementary School, Kindergarten FAQ 2025-2026
   - source: https://masonpubliclibrary.org/about
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: town Mason
   - note: About page: "We continue to serve as the Mason Elementary School library". FAQ: "your child will have 45 minutes of music, art, or PE (the special schedule will be shared by the classroom teacher) once a day and they will visit the Mason Town Library once a week." The FAQ is for 2025-26; no 2026-27 statement was found. Raw: raw/day/masonpubliclibrary-about.txt; raw/day/kindergarten-faq-2025-26.txt
4. The Town of Mason's library page lists the library's hours as Tuesday 12:00 to 7:00 p.m., Wednesday 11:00 a.m. to 7:00 p.m. and Thursday 12:00 to 4:00 p.m., with curbside pickup, at 16 Darling Hill Road (603-878-3867).
   - citation: Town of Mason, Library page
   - source: https://www.masonnh.us/library
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: town Mason
   - note: Page text: "Open to the public: | Tuesday: 12:00pm to 7:00pm | Wednesday: 11:00am to 7:00pm | Thursday: 12:00pm to 4:00pm". The library's own site shows only "Today | Closed" in its hours panel and its calendar showed one September event when read, so these town-page hours are the only hours found; a June 2022 town post listed Tuesday as 12 to 4 p.m., so the hours have changed. Read in Chrome on December 5, 2026 (the town site returned HTTP 403 to automated requests). Raw: raw/browser/masonnh-library-page.txt; raw/browser/masonnh-library-play-dates-post-2022.txt

## town-recreation-and-summer: Recreation, After-School and Summer Programs

- kind: local
- question_type: help
- description: Town recreation, after-school and summer programs, youth sports and camps, and their costs and scholarships

1. Healthy Kids Programs' Mason page lists 2026 summer camp pricing of $205 a week for Monday to Friday, 8:00 a.m. to 4:00 p.m., drop-in care at $50 a day and a 10% discount for siblings, school faculty, first responders, military families or full payment by June 1, and says "Summer 2027 Coming Soon!"; it does not name where the camp meets.
   - citation: Healthy Kids Programs, Mason Elementary School page, summer camp pricing
   - source: https://www.healthykidsprograms.com/program/mason
   - as_of: 2026-12-05
   - review_by: 2027-12-05
   - place: town Mason
   - note: Page text: "The weekly rate for full-day summer camp is $205 per week."; "Drop-in care is available at a rate of $50 per day."; "Summer 2027 Coming Soon!". The pricing is for summer 2026; 2027 prices and dates are not posted. The Boys & Girls Club of Souhegan Valley's after-school vans serve Milford, Amherst, Mont Vernon and Wilton schools, not Mason (town/Milford/elementary-schools-and-daily-life.md, town-recreation-and-summer 4). Raw: raw/day/healthykids-mason-page.txt

## day_healthy_kids_mason_prices_2026_27: Healthy Kids Before- and After-School Prices at Mason Elementary, 2026-27

- unit: dollars
- period: 2026-27 school year (prices posted on the Healthy Kids Programs Mason page); year: 2027
- source: Healthy Kids Programs, Mason Elementary School — https://www.healthykidsprograms.com/program/mason
- as_of: 2026-12-05
- raw: raw/day/healthykids-mason-page.txt
- topic: district-school-day-and-calendar
- place: district Mason
- note: Value is the posted price in dollars, per month unless the row says per day. Prices are before the $100 registration fee per child (at most two children per family charged), a 10% sibling discount, a $13 monthly discount for a child in both programs 4 or 5 days a week, a $10 schedule change fee and a 3% plus $0.30 card fee. The last row is **derived**: $193 + $282 - $13.

| Place | Program and schedule | Value | Basis |
|---|---|---|---|
| Mason (district 345) | Before school (from 7:00 a.m.), 4 or 5 days a week | 193 | per month |
| Mason (district 345) | Before school, 2 or 3 days a week | 148 | per month |
| Mason (district 345) | Before school, 1 day a week | 93 | per month |
| Mason (district 345) | Before school, drop-in | 20 | per day |
| Mason (district 345) | After school (to 6:00 p.m.), 4 or 5 days a week | 282 | per month |
| Mason (district 345) | After school, 2 or 3 days a week | 215 | per month |
| Mason (district 345) | After school, 1 day a week | 133 | per month |
| Mason (district 345) | After school, drop-in | 30 | per day |
| Mason (district 345) | Both programs, 4 or 5 days a week (derived) | 462 | per month |

## day_meal_prices_2026_27: School Meal Prices at Mason Elementary, 2026-27

- unit: dollars
- period: 2026-27 school year (Student Handbook revised August 11, 2026; SAU 89 food service pages); year: 2027
- source: Mason Elementary School Student Handbook 2026-2027, Food Service Program — https://drive.google.com/file/d/1mSj-1p22okTr_HBCK14mVY6TyzfTJtec/view?usp=sharing
- as_of: 2026-12-05
- raw: raw/day/student-handbook-2026-27.txt; raw/day/sau89-food-service-overview.txt; raw/day/sau89-free-reduced-meals.txt
- topic: district-meals
- place: district Mason
- note: Meal prices include milk or juice except the last row. The Free & Reduced Meals page gives reduced breakfast as $0.00; the handbook and overview give $0.30 (see district-meals 3). The handbook also lists a $5.00 lunch for non-staff adults; the overview page lists adult (staff and other adults) lunch at $4.50.

| Place | Meal | Value | Note |
|---|---|---|---|
| Mason (district 345) | Full-price student breakfast | 2.00 | includes milk or juice |
| Mason (district 345) | Reduced-price student breakfast | 0.30 | Free & Reduced Meals page says 0.00 |
| Mason (district 345) | Full-price student lunch | 3.05 | includes milk or juice |
| Mason (district 345) | Reduced-price student lunch | 0.40 | |
| Mason (district 345) | Staff breakfast | 3.00 | includes milk or juice |
| Mason (district 345) | Staff lunch | 4.50 | includes milk or juice |
| Mason (district 345) | Non-staff adult lunch | 5.00 | handbook only |
| Mason (district 345) | Milk or juice bought separately | 0.50 | |

## day_elementary_bus_runs_2026_27: Mason Elementary Bus Runs, 2026-27 (derived)

- unit: number
- period: 2026-27 school year, SAU 89 "Mason Elementary School Morning & Pickup Routes 2026-2027" (Butler's Bus Service); year: 2027
- source: Mason School District, Transportation — https://www.sau89.nh.gov/apps/pages/index.jsp?uREC_ID=4462302&type=d&pREC_ID=2731328
- as_of: 2026-12-05
- raw: raw/day/sau89-elementary-bus-routes-2026-27-cleaned.txt
- topic: district-transportation
- place: district Mason
- note: **Derived.** Value is minutes: for a morning run, from the first pickup to arrival at the school; for an afternoon run, from leaving the school to the last stop. A child picked up later or dropped earlier rides less. The sheet lists home stops by house number; the saved copy keeps only times and street names. The sheet prints one Bus 2 stop as "8:20 PM"; read here as a.m.

| Place | Run | Value | First pickup or departure | Arrival at school or last stop | Stops (not counting the school) |
|---|---|---|---|---|---|
| Mason (district 345) | Bus 1 morning | 41 | 8:05 a.m. (Mitchell Hill Rd) | 8:46 a.m. | 22 |
| Mason (district 345) | Bus 1 afternoon | 41 | 3:30 p.m. (leaves school) | 4:11 p.m. (Mitchell Hill Rd) | 22 |
| Mason (district 345) | Bus 2 morning | 48 | 8:04 a.m. (Brookline Rd) | 8:52 a.m. | 21 |
| Mason (district 345) | Bus 2 afternoon | 43 | 3:30 p.m. (leaves school) | 4:13 p.m. (Batchelder & Pratt Pond Rd) | 21 |

## day_no_school_weekdays_2026_27: Weekdays With No School at Mason Elementary, 2026-27

- unit: number
- period: 2026-27 school year (calendar approved April 20, 2026); year: 2027
- source: Mason Elementary School Calendar, 2026-2027 — https://drive.google.com/file/d/1og8UdQTH-H2V9MOfj2M7oUGKmDidzNWY/view?usp=sharing
- as_of: 2026-12-05
- raw: raw/day/school-calendar-2026-27.txt
- topic: district-school-day-and-calendar
- place: district Mason
- note: Value is the number of weekdays off; counts for multi-day recesses are **derived** by counting weekdays. Healthy Kids Programs says it has no care on "holidays, snow days, or school closures" and its Schools Out program for 2026-27 is "Coming Soon" (see district-school-day-and-calendar 6). The calendar lists no early-release days. Dates before the first student day are included for completeness.

| Place | Date | Reason (as printed) | Value |
|---|---|---|---|
| Mason (district 345) | August 26–27, 2026 | Teacher Workshop Days (before students return) | 2 |
| Mason (district 345) | August 28, 2026 | No School | 1 |
| Mason (district 345) | September 7, 2026 | Labor Day | 1 |
| Mason (district 345) | September 8, 2026 | No School - Primary Day | 1 |
| Mason (district 345) | October 9, 2026 | Teacher Workshop Day | 1 |
| Mason (district 345) | October 12, 2026 | Columbus Day | 1 |
| Mason (district 345) | November 3, 2026 | Teacher Workshop Day | 1 |
| Mason (district 345) | November 11, 2026 | Veterans Day | 1 |
| Mason (district 345) | November 24, 2026 | No School - Parent Teacher Conferences | 1 |
| Mason (district 345) | November 25–27, 2026 | Thanksgiving Recess | 3 |
| Mason (district 345) | December 23, 2026 – January 1, 2027 | Holiday Recess | 8 |
| Mason (district 345) | January 18, 2027 | Martin Luther King Day | 1 |
| Mason (district 345) | February 22–26, 2027 | Winter Recess | 5 |
| Mason (district 345) | March 9, 2027 | Teacher Workshop Day | 1 |
| Mason (district 345) | April 26–30, 2027 | Spring Recess | 5 |
| Mason (district 345) | May 31, 2027 | Memorial Day | 1 |

## day_infant_toddler_centers_near_mason: Drive Times From Mason Elementary to Nearby Licensed Child Care Centers (derived)

- unit: number
- period: Licensed programs in the site's NH DHHS Child Care Search data, queried December 5, 2026; routes asked December 5, 2026; year: 2026
- source: NH DHHS Child Care Search (as loaded in the site's database) and the OSRM demo router — https://router.project-osrm.org
- as_of: 2026-12-05
- raw: raw/day/child-care-centers-drive-times-from-mason-elementary.csv
- topic: town-child-care
- place: town Mason
- note: **Derived.** Value is driving minutes from Mason Elementary (13 Darling Hill Road, Mason) with no traffic; the road miles are in the Note column. Group centers only (family child care homes omitted). Every center is flagged for infants and toddlers in the data, but the Youngest age column shows the lowest age each license lists (Hollis Academy for Children lists 24 months and Early Learning Center Of Milford 12 months, so ask them about babies); the Head Start row serves ages 33 to 72 months and has no infant or toddler places. Scribbles' coordinates are rounded. Whether a center has openings or a waitlist is not in this table.

| Place | Program | Value | Road miles | Youngest age (months) |
|---|---|---|---|---|
| Brookline (town 71) | Scribbles Early Learning Center | 15.9 | 6.3 | 2.8 |
| Brookline (town 71) | Creative Imaginations Child Care Center | 16.2 | 6.5 | 1.4 |
| Wilton (town 571) | Tumbleweeds Child Care | 21.2 | 11.0 | 1.4 |
| Milford (town 357) | Early Learning Center Of Milford | 25.3 | 12.0 | 12.0 |
| Milford (town 357) | Nellie's Treehouse | 25.6 | 12.2 | 1.4 |
| Milford (town 357) | Growing Imaginations Early Learning Center | 28.2 | 14.4 | 1.4 |
| Hollis (town 259) | Little Beginnings Schoolhouse | 25.2 | 11.0 | 1.4 |
| Hollis (town 259) | Hollis Academy For Children | 26.5 | 11.4 | 24.0 |
| Peterborough (town 431) | Monadnock Community Early Learning Center | 33.5 | 16.2 | 1.4 |
| Milford (town 357) | CAPHR Head Start Milford (Head Start) | 29.8 | 14.3 | 33.0 |

## For another file

- **Money and governance (agent 4):**
  - The SAU 89 "Parent & Family Resources" page links the "Tuition Agreement with Milford School District (PDF)," "The agreement governing our students' enrollment in Milford": https://drive.google.com/file/d/1M3QhiPUGodTWR9a1AwBgZz5PtwUU50VL/view?usp=drive_link (page saved at raw/day/sau89-parent-family-resources.html). The contract's text was not read here.
  - The 2026-27 handbook (raw/day/student-handbook-2026-27.txt, pages 2 and 3) lists the School Board's officers and members with term years and shows one person as "Superintendent/Principal" and a separate Director of Student Services (for P14.2 and P20.3).
  - The SAU 89 site's menu has "Open Enrollment" (uREC_ID=4462305, pREC_ID=2731508) and "Mason Mustang Scholarship" (uREC_ID=4462943, pREC_ID=2732920) pages; I did not read them (the Mustang page exists, answering the existence part of the P9.3 premise).
- **Learning and support (agent 2):**
  - Mason School Club (the parent group, P6.3): district-volunteers-and-partners 3 above; the club's Meetings & Minutes agendas and minutes (Google Drive) were not read.
  - The "Mason House System" page (raw/day/sau89-house-system.txt): houses across grades, a House Sorting Ceremony and seven values; the principal's November newsletter explains "Free Choice" and "Fun Friday" blocks used for "targeted support" and catching up on assignments.
  - The kindergarten FAQ says kindergartners have "45 minutes of music, art, or PE ... once a day"; the handbook's recess guideline requires outside recess "weather permitting."
  - The handbook names a Director of Student Services who is also school psychologist and BCBA, a nurse, a speech-language pathologist and an occupational therapist.
- **Milford from Mason (agent 3):**
  - SAU 89's closings page and the handbook (page 8) say Mason students at Milford may have a delay or closing for Mason's roads while Milford is open; parents may drive them or accept an excused absence or tardy, and Milford "will provide makeup work" (handbook wording: "it is our understanding").
  - The handbook says the district's buses also carry middle and high school students to Milford.
- **Earlier files:** nothing found contradicts them. The library's district-practices kindergarten-entry-cutoff 62 and district-preschool 67 match the 2026-27 handbook (same September 30 cutoff, same preschool hours). The kindergarten FAQ the library cites is for 2025-26; the 2026-27 handbook repeats its hours and age rule.

## Not retrieved

- https://www.masonnh.us/ (Town of Mason site; pages found by search include /node/12391 "Outside Play Date", /node/12396 and /home/news/2023-librarys-summer-fun-program): HTTP 403 to curl and WebFetch. Search result text suggested the library's hours and a 2023 summer program, but no page was read, so nothing from it is cited. The main session can open them in a browser for library hours, play dates, the town's recreation, road and police information. **Browser pass, December 5, 2026:** read in Chrome: the Library page (town-library-services 4: Tuesday 12 to 7, Wednesday 11 to 7, Thursday 12 to 4) and the 2022 play-dates post (stale: summer 2022, not used for programs); not read: the Mason library's Tot Time and story-time schedules (the library's own site shows one stale September event).
- https://www.wadleighlibrary.org/ (Milford's Wadleigh Memorial Library: summer reading, children's programs, cards for non-residents): HTTP 403 to curl and WebFetch. **Browser pass, December 5, 2026:** not tried: Milford's library is outside Mason's town; no Milford page was needed for these questions.
- https://masonpubliclibrary.org/calendar and the "Hours" panel on its home page: the content loads by script and was empty in the page text. Hours, children's program times and the summer reading dates are unknown. The library's phone is 603-878-3867. **Browser pass, December 5, 2026:** opened in Chrome after the page scripts ran: the hours panel shows only "Today | Closed" and the calendar one stale September event; the town page's hours are used (town-library-services 4).
- Healthy Kids Programs' enrollment app for Mason (https://app.tryplayground.com/listings/yUofGLDO4jFXZdXZhd4V): a script-driven app, not fetched; availability, wait list and any scholarship acceptance at Mason are unknown. The company page's "Registration Fees" block shows $100 per child for 2026-27. **Browser pass, December 5, 2026:** read in Chrome (the listing loads by script): session August 31, 2026 to June 16, 2027, subsidized care accepted, license number 35339, $93 to $475 a month for before and/or after care (district-school-day-and-calendar 14); not stated: availability, wait list or places.
- Scanned PDFs on the SAU 89 site that were not transcribed: the "EFD – Meal Charge Policy" (https://4.files.edl.io/a35b/02/20/26/220217-e4835e39-70c6-4199-b6d9-3d55dc25c049.pdf), Policy JH Attendance, Policy IHCA Summer Activities, Policy IIC Instructional Time, Policies IC and ICA (school year and calendar), Policy EEA Student Transportation Services (who is eligible for a bus), Policy EG Communication Plan, Policy KI Visitors, the Student Wellness procedure, and the Mason School Club minutes. Any could hold detail on missed buses, summer programs, flyers or holidays. **Browser pass, December 5, 2026:** read with on-device text recognition after finding the links in Chrome: Policy JH (district-school-day-and-calendar 15), IC and ICA (district-school-day-and-calendar 16), IIC and IHCA (see Mason's learning file); EEA was already transcribed in Milford's file; read but not used: KI (visitors sign in at the office), EG, IJO; not read: the meal charge policy (EFD, on a different file host), the Student Wellness procedure and the Mason School Club minutes.
- Traffic, speed, crossing and drop-off layout at the school (P11.3): nothing in the school's pages; a web search for Route 31, Darling Hill Road and a school zone found no source; an OpenStreetMap Overpass query for road names near the school timed out (HTTP 502 at two mirrors). The NH DOT's 2011 block grant bookmap for Mason (https://ftp.granit.unh.edu/NHDOT/Block%20Grant%20Aid%20Town%20Maps/2011/2011_BOOKS/MASON_Bookmap.pdf) came up in a search and was not read.
- Child care providers' own pages for infant and toddler openings, waitlists and tuition (Brookline, Milford, Wilton, Hollis centers): a web search for one Brookline center found only aggregator listings (not cited); the site's data has the DHHS availability and listed rates.
- The Grade 1 and Grade 2 teacher pages (uREC_ID=4462428, pREC_ID=2731608 and 2731609) list only teacher bios; no class homework policies are posted.
- Web searches used: 5 of 8 (library programs, library hours, Foster Grandparent sites in Hillsborough County, Route 31 and the school's traffic, one Brookline center's tuition). None was refused.
- **Spot checks** (against raw copies): (1) district-school-day-and-calendar 3, the after-school price "4/5 Days per week: $282 per month" and the drop-in "$30 per day", found in raw/day/healthykids-mason-page.txt; (2) district-meals 2, "Full price student lunch $3.05 (Includes Milk or Juice)" and the December menu's "LUNCH PRICE $3.05", found in raw/day/student-handbook-2026-27.txt and raw/day/lunch-menu-2026-12.txt; (3) kindergarten-entry-cutoff 1 and district-transportation 1, the policy's "five before September 30" and the bus sheet's Bus 2 morning run (8:04 a.m. first stop, 8:52 a.m. arrival, 48 minutes), found in raw/day/policy-JEB-age-of-entrance.txt and raw/day/sau89-elementary-bus-routes-2026-27-cleaned.txt.
