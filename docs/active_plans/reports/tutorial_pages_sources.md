# Tutorial pages source inventory

Task A inventory for the catalog in `docs/TUTORIAL_CATALOG.md`. The catalog contains 17 lesson
sources. Workbooks listed here are generated student XLSX files; no existing Google Sheets
spreadsheet URL was verified as a student template destination. Students should open the supplied
XLSX locally or in Google Sheets and make a personal copy before editing online. Renderer-level
opening guidance should cover this once; lesson steps retain worksheet-specific actions.

| Source | Workbook group | Setup and continuity | Assets, attribution, and rights | Destinations |
| --- | --- | --- | --- | --- |
| `tutorial_data/babies/babies_1_z_test.md` | Standalone Babies 1 workbook | Use the supplied student XLSX; includes data and Part 1 work sheets. | `babies/assets/babies_1_image1.png` through `babies_1_image10.png` are referenced by source. No per-image creator or license statement was found; provenance and reuse terms need confirmation. | Removed old instructor-template URL; no reviewed student template destination. |
| `tutorial_data/babies/babies_2_t_test.md` | Standalone Babies 2 workbook | Use its supplied student XLSX; data are included, and the prior source tab is available to reset practice edits. | `babies/assets/babies_2_image1.png` and `babies_2_image2.png` are referenced. Creator/license not stated in source. | No template URL found. |
| `tutorial_data/babies/babies_3_two_sample_t_test.md` | Standalone Babies 3 workbook | Use supplied XLSX, which contains both hospitals' observations. | No image reference found in this lesson. | Removed old instructor-template URL; no reviewed student template destination. |
| `tutorial_data/microbes/microbes_1_z_test.md` | Standalone Microbes 1 workbook | Use generated XLSX; observations are supplied in the named worksheet. | `microbes/assets/microbes_1_z_test_image1.png`, `microbes_1_z_test_image2.png`, `t_distributions.png`; source does not state creator/license. | Removed repeated legacy course-workbook link. Documentation links in lesson are explanatory sources, not workbook destinations. |
| `tutorial_data/microbes/microbes_2_t_test.md` | Standalone Microbes 2 workbook | Use generated XLSX; original observations supplied. | `microbes_2_t_test_image1.png`, `t_distributions.png`; creator/license not stated. | Removed repeated legacy course-workbook link. |
| `tutorial_data/microbes/microbes_3_two_sample_t_test.md` | Standalone Microbes 3 workbook | Use generated XLSX; 2014 and 2024 observations supplied. | `microbes_3_two_sample_t_test_image1.png`, `microbes_3_two_sample_t_test_image2.png`, `t_distributions.png`; creator/license not stated. | Removed repeated legacy course-workbook link. |
| `tutorial_data/microbes/microbes_4_f_test.md` | Standalone Microbes 4 workbook | Use generated XLSX; observations supplied in the named worksheet. | `microbes_4_f_test_image1.png`; creator/license not stated. | Removed repeated legacy course-workbook link. |
| `tutorial_data/microbes/microbes_5_anova.md` | Standalone Microbes 5 workbook | Use generated XLSX; five-year observations supplied. | `microbes_5_anova_image1.png`, `microbes_5_anova_image2.png`; creator/license not stated. | Removed repeated legacy course-workbook link. |
| `tutorial_data/caffeine/caffeine_1_descriptive_statistics.md` | Shared `Dr_Caffeines_All_Nighter_Academy_Student_Workbook.xlsx` | Part 1 starts the personal workbook. Workbook includes all 25 observations and blank formula answers. | `caffeine/assets/caffeine_art_01.jpg` plus chart assets used in source. Original class material is acknowledged, but individual art creators and licenses are not specified. | Removed the old class-template destination; no reviewed student template destination. |
| `tutorial_data/caffeine/caffeine_2_linear_regression.md` | Same shared Caffeine workbook | Continue in the personal copy from Part 1, or start a fresh copy; workbook repeats all observations. | `caffeine_art_02.png` through `caffeine_art_14.png` (with numbered gaps as present), `caffeine_sleep_score_model_comparison.png`, and `caffeine_sleep_score_scatter.png`; attribution/license not stated per asset. | No reviewed student template destination. |
| `tutorial_data/caffeine/caffeine_3_quadratic_regression.md` | Same shared Caffeine workbook | Continue in the same personal copy from Parts 1 and 2. Starting fresh remains supported because the workbook repeats observations and supplies linear-comparison formulas. | Uses Caffeine artwork and generated analysis figures listed above; attribution/license not stated per asset. | No reviewed student template destination. |
| `tutorial_data/petase/petase_1_linear_regression.md` | Standalone PETase workbook | Use generated student XLSX; lesson explicitly identifies the teaching data as synthetic. | `petase/assets/petase_01.png`, `petase_02.png`; first is described as PET packaging examples from the original tutorial. Creators and licenses are not stated. | No template URL found. |
| `tutorial_data/dog_cat/dog_cat_precision_recall.md` | Standalone dog/cat workbook | Use `dog_cat_precision_recall.xlsx`; exercise states its 100-photo data are made up. | No image reference found in lesson. | No template URL found. |
| `tutorial_data/bacteria_battle/bacteria_battle.md` | Standalone Bacteria Battle workbook | Use `bacteria_battle.xlsx`; compare two charts. | `bacteria_battle/assets/microbe_detectives.webp`; adapted from a 2026 student-group tutorial. The group is not named and artwork rights/license are not stated. | No template URL found. |
| `tutorial_data/brain_rot/brain_rot.md` | Standalone Brain-Rot workbook | Use `brain_rot.xlsx`; preserve the scenario's sequence and unanswered checkpoint. | Six local cartoons: `ban_strategy.webp`, `early_bird_night_owl.webp`, `stats_homework.webp`, `jeff_checkpoint.webp`, `cohens_d_calculator.webp`, `senate_celebration.webp`. Source credits a 2026 student-group tutorial and original cartoons; group and reuse terms are not stated. | No template URL found. |
| `tutorial_data/glowing_patient/glowing_patient.md` | Standalone Glowing Patient workbook | Use generated student XLSX; expected proportions and observed counts are explicitly simulated. | `glowing_patient/assets/cetirizine_pack.webp`; product image rights and creator are not stated. | No template URL found. |
| `tutorial_data/rapid_test/rapid_test.md` | Standalone Rapid Test workbook | Use generated student XLSX; 1,000 patients are simulated from the group's outcome counts. | `rapid_test/assets/dr_maya_rapid_test.webp`; adapted from a 2026 student-group tutorial. Group and image rights/license are not stated. | No template URL found. FDA and other informational references in prose are sources, not workbook destinations. |

## Reconciliation notes

- Workbook grouping follows the catalog and `docs/TUTORIAL_CATALOG.md` build directions: 17 pages,
  15 workbooks, with exactly one shared workbook for Caffeine Parts 1-3.
- Old spreadsheet URLs in Babies, Microbes, and Caffeine were not reviewed as student-copy links.
  They have been removed from lesson prose. Documentation and scientific references elsewhere in
  the lessons remain separate from workbook destinations.
- A local asset reference shows what the compiler needs to package; it does not establish copyright,
  permission, public attribution, or suitability for publication. Confirm provenance and terms for
  each asset before public release where current source notes are insufficient.
- No Drive import, sharing, or live Google Sheets behavior was exercised. The XLSX route is the
  documented offline path; Google Sheets conversion and calculation behavior remain unverified.

## Outbound links found in lesson sources

- `tutorial_data/babies/babies_1_z_test.md`: [NIST guide to tests of a process
mean](https://www.itl.nist.gov/div898/handbook/prc/section2/prc.htm).
- `tutorial_data/babies/babies_2_t_test.md`: [NIST guide to tests of a process
mean](https://www.itl.nist.gov/div898/handbook/prc/section2/prc.htm).
- `tutorial_data/babies/babies_3_two_sample_t_test.md`: [Google Sheets T.TEST documentation](https://support.google.com/docs/answer/6055837?hl=en).
- `tutorial_data/bacteria_battle/bacteria_battle.md`: none.
- `tutorial_data/brain_rot/brain_rot.md`: none.
- `tutorial_data/caffeine/caffeine_1_descriptive_statistics.md`: none.
- `tutorial_data/caffeine/caffeine_2_linear_regression.md`: none.
- `tutorial_data/caffeine/caffeine_3_quadratic_regression.md`: none.
- `tutorial_data/dog_cat/dog_cat_precision_recall.md`: none.
- `tutorial_data/glowing_patient/glowing_patient.md`: none.
- `tutorial_data/microbes/microbes_1_z_test.md`: none.
- `tutorial_data/microbes/microbes_2_t_test.md`: none.
- `tutorial_data/microbes/microbes_3_two_sample_t_test.md`: none.
- `tutorial_data/microbes/microbes_4_f_test.md`: none. The legacy Google Docs destination was removed; the source points students to the next lesson in the tutorial catalog's Microbial diversity section.
- `tutorial_data/microbes/microbes_5_anova.md`: none.
- `tutorial_data/petase/petase_1_linear_regression.md`: none.
- `tutorial_data/rapid_test/rapid_test.md`: [Screening for HIV: Student's guide](https://www.cdc.gov/eis/downloads/xscreening-hiv-student-871-703.pdf#page=12); [STAT 415: Simple linear regression](https://online.stat.psu.edu/stat415/Lesson12); [Understanding at-home COVID-19 antigen diagnostic test results](https://www.fda.gov/medical-devices/coronavirus-covid-19-and-medical-devices/understanding-home-otc-covid-19-antigen-diagnostic-test-results).
