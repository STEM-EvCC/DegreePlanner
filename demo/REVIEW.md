# STEM and health demo: review notes

The demo at `demo/` is a separate copy of the Degree Planner for EvCC's sciences, health sciences, Advanced Manufacturing and Aviation programs. It reads `demo/data.json` only. The live planner, PathwaysData and the Pathways site don't see any of it.

Live demo (once this branch is merged and Pages has updated): `https://stem-evcc.github.io/DegreePlanner/demo/`

## What's in it

| Area | EvCC programs | Transfer and next-step data |
|---|---|---|
| Sciences | Biology AS-T Track 1, Chemistry AS-T Track 1, Geology AS-T Track 1, Physics and Astronomy AS-T Track 2 | Biology at 9 schools; chemistry, biochemistry, physics, astronomy and geology at UW Seattle, UW Bothell, WWU, WSU Pullman, CWU, EWU; statewide AS-T Track 1 and 2 agreements |
| Nursing | Associate in Nursing DTA/MRP (RN), Associate in Pre-Nursing DTA/MRP | Pre-licensure BSN: UW Seattle, WSU (Spokane, Tri-Cities), Seattle U, SPU, PLU, Northwest U. RN to BSN: UW Bothell, UW Tacoma, WWU, WSU. Statewide nursing agreements |
| Allied health | DTA with Allied Health emphasis | Dental hygiene, sonography, respiratory care, public health, healthcare leadership, nutrition and exercise physiology (10 programs) |
| Health careers | Medical Assistant (certificate, ATA; AAS-T left out for now), Medical Billing and Coding (ATA, 2 certificates), Phlebotomy, Nursing Assistant, EMT, Medical Interpreter (Spanish), Healthcare Risk Management | Career paths with certifications, BLS wages (WA, Seattle area, US), and BAS next steps at Bellevue, Edmonds, Seattle Central, Tacoma CC, LWTech, Skagit, Columbia Basin, CityU |
| Advanced Manufacturing | All 25 AMTEC programs, moved here from the live data | Unchanged from the live data |
| Aviation (added Dec 2026) | Aviation Maintenance: Part 147 curriculum (FAA A&P only, 160 cr), Certificate (75), ATA (90), AAS-T (90). Avionics: Electronics, Aircraft Troubleshooting, Aircraft Avionics Systems, Avionics Technician and Aircraft Electronics Technician certificates; Aircraft Electronics Technician ATA and Airframe/Avionics ATA (125 each) | Career paths for A&P mechanic and avionics technician with FAA, NCATT AET and FCC GROL alignment and BLS wages; CWU BS Aviation Management (Maintenance Management) and Green River BAS Aeronautical Science; online options for A&P holders (Kent State, Utah Valley, Liberty) |

EvCC's 2026-27 catalog has no math degree or math emphasis, so math appears through the degrees above. Fire Science is not included (EvCC doesn't list it under STEM).

### How aviation is modeled

- **The A&P counts as 60 credits.** The certificate, ATAs and AAS-T list the FAA A&P as a 60-credit block (posted as AVA 888). The demo lists the real Part 147 classes in that block (160 credits) and marks the group `capped`, so progress counts at most 60 for it. Hints explain the option for students who already hold an A&P.
- **Quarters offered** come from the 2026-27 class schedule (ctcLink class search for Fall 2026, Winter 2027 and Spring 2027, pasted Dec 1, 2026). There is no summer schedule yet, so summer is inferred only where a cohort can't continue otherwise: Airframe quarter 2 and Powerplant quarter 3 (AMT& 257, 279, 281, 285 have no fall, winter or spring sections) and Avionics quarter 2 for the spring evening cohort. Those entries say "summer from the cohort sequence (inferred)".
- **Cohorts.** AMTS runs eight quarters in a row and Avionics runs two. The 2026-27 schedule runs day cohorts General, then Airframe, then Powerplant (Fall Gen 1, Winter Gen 2, Spring Airframe 1, ... Spring Powerplant 2); the program maps list Powerplant before Airframe. Courses carry a `cohort` id and an `order`, and the route planner places each quarter as one block, in that order, waiting for earlier blocks of the same sequence. A block may go over the credits-per-quarter setting when it has the quarter to itself. With summer on, the AMT ATA route is Gen 1, Gen 2, Airframe 1-3, Powerplant 1-3; with summer off, Powerplant 3 shows as "Couldn't fit".
- **Map.** Aviation Maintenance shows one column per AMTS quarter (`layout_overrides.col`), and Avionics has its own lane. Because every 200-level AMT class needs all 11 General classes (297 arrows), the map draws one dashed box around the General classes, one around the 200-level classes and one arrow between. Selecting a course still shows its own arrows.
- **Ties the catalog doesn't state.** AMT 276 and AVIO 102, 103, 106 and 202 list no prerequisite in the catalog. The demo ties them to their cohort (AMT 276 like the other 200-level AMT classes; AVIO 102, 103 and 106 with AVIO 101; AVIO 202 after AVIO 101) so plans keep the cohort together. Their `prereq_text` stays empty.
- These changes live in `demo/build_demo.py`; the live planner is untouched.

Every university entry carries its sources and a `verified` status (see **Data & sources** in the demo's footer). Most are "partial": several universities' equivalency tools and catalogs load only with scripts and couldn't be read, so some course matches are by subject and flagged "confirm" in their notes.

## Editing

- Facts: edit `demo/data.json`, then run `python3 demo/validate.py` (same checks as PathwaysData, plus the `science`, `health` and `aviation` areas, and the demo-only `capped`, `cohort` and `order` fields).
- Page: the demo page is generated from the live `index.html` so it keeps every fix made there. After changing `index.html` or `demo/explore.js`, run `python3 demo/build_demo.py`.
- When a program is approved, move its entries into PathwaysData's `data.json` (add `science`/`health`/`aviation` to the schema's area list first, and port the `capped` and `cohort` handling from `demo/build_demo.py` to `index.html` before moving aviation).

## Questions for you

### Catalog questions (EvCC)
1. ~~**Physics and Astronomy AS-T**: the printed blocks add to 85 credits, but the page says 90.~~ **Decided:** the total is 90. The demo adds a 5-credit "Additional credits to reach 90" block, to plan with an advisor, until the catalog says where they come from.
2. **Chemistry AS-T**: the 93 total assumes the physics choices. With BIOL& 221-223 instead it's 94.5.
3. **PHYS& 116** lists PHYS& 114 as its prerequisite, not PHYS& 115. **PHYS& 115** lists MATH 138. Is MATH 138 current?
4. **Geology AS-T** electives include MFG T 105 at 20 credits.
5. ~~**Biology AS-T** physics~~ **Decided:** added an advisor note (plan on PHYS& 114-116 or the calculus series and check each school) and a hint on the PHYS& 114 choice.
6. **Nursing admission criteria** (points, GPA, deadlines, tests): **Decided:** the Nursing office can supply them, but they stay out of the demo for now. The demo shows only what the catalog says.
7. **Medical Assistant AAS-T**: blocks add to 98, catalog says 99. **Decided:** the AAS-T is left out of the demo for now (the certificate and ATA stay). Also unresolved for the certificate and ATA: The line "HLTH 130 or BIOL 105 or ANTH& 206 and BIOL& 231 and 232" is modeled as pick one of the first three. "BUS 130 or MATH/TS 76" has no credit value (counted as 5).
8. **Medical Billing and Coding ATA**: no total-credits line (blocks add to 90). Its elective list names CL 105, which isn't in the 2026-27 course catalog.
9. **EMT certificate** lists a 30-credit residency minimum and a Diversity requirement that can't apply to a 13-16 credit certificate.
10. Should Billing and Coding list CPC, CPB and CBCS? Only AHIMA's CCA is named in the catalog.

### Transfer questions
11. **UW physics credit**: does UW credit EvCC PHYS& 241-243 as PHYS 121-123, or as 121, 122 and 2XX? UW teaches E&M second; EvCC teaches it third. UW's 2024 Everett planning sheet shows PHYS& 242 as PHYS 2XX. This affects UW Physics, Astronomy **and the live engineering data**, which maps 242 to PHYS 122.
12. **UW Seattle Biology** is a single BS/BA from Fall 2026 (the EEC, MCD, Physiology and Plant options are gone). **WWU Biology** is one BS with seven concentrations.
13. **UW Tacoma** has no Biology major; BS Biomedical Sciences is listed under Biology. Keep it there?
14. **CWU** recommends the AA-DTA over the AS-T for Biology (AS-T students owe extra general education).
15. **WSU RN to BSN**: does WSU accept the ADN's built-in nutrition credits and ANTH& 206 for its Human Nutrition and Intro to Sociology requirements?
16. **Seattle U Nursing**: which EvCC courses count for Introductory Biology and College Algebra?
17. **Statewide nursing agreements**: the Pre-Nursing DTA/MRP (2020) was due for renewal by Summer 2025. Is there a newer one?
18. Add Saint Martin's, Walla Walla, EWU or WGU nursing? Community-college RN to BSN programs (Bellevue, LWTech)? Bellevue and Tacoma CC sonography (associate level)?
19. **WWU RN to BSN**: is there an Everett cohort? The application page lists Everett; the program pages don't.
20. **EWU dental hygiene**: how do EvCC's two-course chemistry and A&P map to EWU's three-course series?
21. **WWU Geology**: admissions lists the BS as direct admission; the department still describes a Phase I/II step. **WWU Biochemistry**: BIOL 204 and 205, or only 205?
22. **UW Astronomy deadline**: catalog says Apr 5 and Oct 5; department says the third Friday of autumn and spring quarters.
23. **Healthcare Risk Management certificate**: which career direction should it point to? Next steps currently assume healthcare management.
24. Not included because no readable page gave requirements: WSU Biochemistry, CWU BS Geology (only Environmental Geological Sciences is in).

### Aviation questions (Dec 2026)
25. ~~**Quarters offered for AMTS.**~~ **Done:** taken from the 2026-27 class schedule (see "How aviation is modeled"). Still open: summer 2027 sections, and where the swing-shift cohort takes Powerplant (no swing Powerplant sections in fall, winter or spring).
26. ~~**Avionics quarters**~~ **Done:** the 2026-27 schedule has a fall day start (8 a.m. to 2 p.m.) with quarter 2 in winter, and a spring evening start (3 to 9 p.m.). Quarter 2 for the spring cohort is assumed to be summer.
27. **Avionics math.** Checked more places: the 2025-26 and 2026-27 catalogs both list MATH 96 eligibility (or an FAA rating, or eligibility for AMT& 200-level classes); the Advanced Avionics and AET ATA program maps say MATH& 141 eligibility; the Avionics Certificate map says to see a program advisor about math and names a contact for exemptions; Career Bridge lists no math. The demo follows the catalog. Ask the program which is current.
28. **Airframe/Avionics ATA** accepts an "Airframe Program Certificate" for the 60 credits. The demo shows the General and Airframe AMT classes for that block. Is that the right reading?
29. **AMT Certificate core.** The catalog heading says 15 units; the table lists ENGL 98 / TS 98 / ENGL& 101 as one choice plus CMST& 210 and MATH 86 or higher (15 total). The ATA's 30 units only add up if CMST& 210 is required, so the demo treats it as required in both.
30. **Part 147 program page** lists no program code or active term, and says it's not eligible for financial aid and awards no EvCC credential. Should the demo keep it as its own step in the career ladder?
31. **AAS-T transfer partner.** The catalog says the AAS-T is built with a university but doesn't name one, and SBCTC says an AAS-T transfers fully only where the receiving school has an articulation agreement with the college. Options found: CWU BS Aviation Management, Maintenance Management (A&P = 45 credits), Green River BAS Aeronautical Science, and online Kent State (A&P = 30 semester credits), Utah Valley (45 + 15 for an associate degree) and Liberty (up to 45 credit hours). Embry-Riddle Worldwide has a BS in Aviation Maintenance but doesn't publish its A&P credit. Ask the program which school the AAS-T was built with.
32. **Green River BAS** asks for an aviation associate degree with 45+ aviation credits and 20+ general education credits. Confirm that EvCC's AMT and Avionics ATAs qualify (the demo says "confirm").
33. **AJAC apprenticeship.** The catalog has AMTA courses for an Aviation Maintenance Technician apprenticeship (AJAC) but no program page. Should it appear as a career path?
34. **Route quirk (not aviation-only).** When a choice lists courses below the student's placement (e.g. MATH 86 / TS 86, or ENGL 98 / TS 98 / ENGL& 101), the route can drop the requirement or pick the TS course. The same happens in the AMTEC and Medical Assistant programs.
