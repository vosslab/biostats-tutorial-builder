# Tutorial Pages independent walkthrough

Reviewed December 21, 2026, using the working tree based on `ecf5600` and builder
version `26.12.0`. Served the production build at `/biostats-tutorial-builder/`.
Classroom use, Drive upload, and live Google Sheets calculations and chart editing
remain unverified.

## Checks across the collection

- Followed 17 lessons from the catalog and setup through the final tasks and
  reflections. The served lesson bodies, outlines, and 359 worksheet actions
  matched the compiled input. All 17 download links served readable XLSX files
  for 15 distinct workbooks, all 35 image URLs served files, and six outbound
  references matched the compiled input. External destinations were not exercised.
- Headless Chrome 159.0.8154.113 passed 11 Playwright checks, including exact
  Babies E16 clipboard copying, feedback on denied clipboard access, and formula
  text with scripts disabled. The sandboxed browser launch aborted. The retest
  passed outside the sandbox.
- All 17 pages fit at 640 and 1280 CSS pixels wide and 100% and 200% CSS zoom.
  The final numbered step on each page was reachable by keyboard and resolved
  on reload. For each of the 15 lessons with figures, the final figure opened
  by keyboard and Escape returned focus to its link.
- Recalculated selected outcomes from downloaded data using Python, NumPy, and
  SciPy. The local worksheet directions were sufficient without instructor
  assistance except for the original Babies 3 reflection described below.
  The workbook review records the full action and reflection audit.
  [tutorial_pages_workbooks.md](tutorial_pages_workbooks.md)

## Babies

- **`babies_1_z_test/`** (`babies_1_z_test.xlsx`). Joe's claim leads to the
  right-tail test in `Part 1 National Z-Test` with known SD of 1.5 lb.
  E5 and E6 extend through B40. Adding a 12 lb example at B26 changed the count
  from 24 to 25, mean from 7.808 to 7.976 lb, and right-tail p from 0.1573 to
  0.0564. Practice leads to reflection 1. Local path passes.
  [babies_1_z_test.md](../../../tutorial_data/babies/babies_1_z_test.md)
- **`babies_2_t_test/`** (`babies_2_t_test.xlsx`). In `Part 2 National T-Test`,
  estimate SD with `STDEV.S` and use 23 degrees of freedom for the prescribed
  right-tail result (p about 0.154). Practice extends the sample past 30, and
  both reflections compare t with z. The original data tab supplies reset
  values. Local path passes.
  [babies_2_t_test.md](../../../tutorial_data/babies/babies_2_t_test.md)
- **`babies_3_two_sample_t_test/`** (`babies_3_two_sample_t_test.xlsx`). In
  `Fried Foods vs Green Veggies`, summarize 24 weights per hospital, use Welch
  `T.TEST`, and proceed to G7 and G8 for the decision and interpretation.
  Two-tail p is about 0.244 and Joe-greater p about 0.122. The initial page
  let students choose either test but required a right-tail reflection. The
  source owner revised the reflection to use the chosen alternative. The
  manager verified the correction in freshly rendered markup and workbook
  cell A2. Retested the revised page in Chrome at 640 CSS pixels and confirmed
  interpretation instructions for either tail and a working starter download.
  The manager also reran all 11 Playwright checks on the revised build.
  [babies_3_two_sample_t_test.md](../../../tutorial_data/babies/babies_3_two_sample_t_test.md)

## Microbial diversity

- **`microbes_1_z_test/`** (`microbes_1_z_test.xlsx`). On `Microbial Z-Test`,
  apply the benchmark of 4.0 and known SD of 0.6. The assigned lower-tail p
  of about 0.0486 leads to rejection at 0.05. Column B practice leads to
  reflection 1. Local path passes.
  [microbes_1_z_test.md](../../../tutorial_data/microbes/microbes_1_z_test.md)
- **`microbes_2_t_test/`** (`microbes_2_t_test.xlsx`). On `Microbial T-Test`,
  use sample SD and 23 degrees of freedom. Lower-tail p is about 0.1404.
  Compare the other tails and use the practice changes in both reflections.
  Local path passes.
  [microbes_2_t_test.md](../../../tutorial_data/microbes/microbes_2_t_test.md)
- **`microbes_3_two_sample_t_test/`** (`microbes_3_two_sample_t_test.xlsx`).
  In `Two Sample T-Test`, use the stated independence assumption and signed
  2024-minus-2014 statistic. Welch degrees of freedom are about 39.495 and
  lower-tail p about 0.0314. F16 updates after E17 and E18, as the page
  explains. Changing or adding observations leads to the two reflections.
  Local path passes.
  [microbes_3_two_sample_t_test.md](../../../tutorial_data/microbes/microbes_3_two_sample_t_test.md)
- **`microbes_4_f_test/`** (`microbes_4_f_test.xlsx`). On `Two Sample F-Test`,
  form the 2024-to-2014 variance ratio. Lower-tail p is about 0.0221 and
  right-tail p about 0.9779. E18 and the reciprocal ratio with swapped
  degrees of freedom in F18 agree. The practice reflection leads into ANOVA.
  Local path passes.
  [microbes_4_f_test.md](../../../tutorial_data/microbes/microbes_4_f_test.md)
- **`microbes_5_anova/`** (`microbes_5_anova.xlsx`). In `30 Year ANOVA Test`,
  summarize five groups and calculate between- and within-group sums of squares.
  The right-tail p at M2 is about 0.480 for F of about 0.879. The written
  interpretation and two practice reflections address the omnibus result.
  Local path passes.
  [microbes_5_anova.md](../../../tutorial_data/microbes/microbes_5_anova.md)

## Dr. Caffeine

All three routes serve `Dr_Caffeines_All_Nighter_Academy_Student_Workbook.xlsx`.
Parts 2 and 3 explain how to keep using the Part 1 copy. A disposable copy
with the calculated 7.16 in `Sample Mean!E2` retained it after saving and
reopening and also contained the Part 3 work and reflection tabs.

- **`caffeine_1_descriptive_statistics/`**. In `Sample Mean`, find the mean,
  median, and sample SD for both variables. Sleep values are 7.16, 7.00 and
  2.37 hours. Reflection 1.3 calls for both summaries with units and follows
  prompts 1.1 and 1.2. Local path passes.
  [caffeine_1_descriptive_statistics.md](../../../tutorial_data/caffeine/caffeine_1_descriptive_statistics.md)
- **`caffeine_2_linear_regression/`**. In `Linear Regression`, predict the
  scatterplot, fit the line, predict at seven hours and test the slope. Linear
  R squared is about 0.347. Prompts 2.1 through 2.7 end by asking if a line
  captures the pattern. Local reading path passes.
  [caffeine_2_linear_regression.md](../../../tutorial_data/caffeine/caffeine_2_linear_regression.md)
- **`caffeine_3_quadratic_regression/`**. In `Quadratic Regression`, align
  predictors, fit and test the quadratic term, and compare fits. Quadratic
  R squared is about 0.847 for the same 25 observations. Prompts 3.4 and 3.5
  appear before 3.3 alongside the relevant calculation. All seven numbers
  resolve to the correct rows. The final reflections address causation and
  extrapolation to 16 hours. Local reading path passes.
  [caffeine_3_quadratic_regression.md](../../../tutorial_data/caffeine/caffeine_3_quadratic_regression.md)

## Standalone lessons

- **`petase_1_linear_regression/`** (`petase_1_linear_regression.xlsx`). The
  `Bradford illustrative` tab and lesson identify synthetic data. Follow blank
  subtraction, calibration and residual charts, interpolation, and the final
  report at J13 and reflection 1. F13:F15 applies the dilution factor once and
  gives about 1.50, 5.03, and 2.00 mg/mL. The report distinguishes total protein
  from PETase abundance. Local reading path passes.
  [petase_1_linear_regression.md](../../../tutorial_data/petase/petase_1_linear_regression.md)
- **`dog_cat_precision_recall/`** (`dog_cat_precision_recall.xlsx`). In
  `Dog and cat photos`, the 100 photos include 18 true positives, 6 false
  positives, 2 false negatives, and 74 true negatives. Precision uses selected
  photos (18/24) and recall uses all dog photos (18/20). Change and restore two
  predictions before the last reflection about reversing the target. Local path passes.
  [dog_cat_precision_recall.md](../../../tutorial_data/dog_cat/dog_cat_precision_recall.md)
- **`bacteria_battle/`** (`bacteria_battle.xlsx`). On `Colony counts`, use the
  same 95 and 105 counts and common maximum of 120 with chart minima of 0 and 80.
  E2 and E3 give 10 colonies and about 10.53% increase. Reflection 5 asks for a
  report to the judges on graph scales. Local reading path passes.
  [bacteria_battle.md](../../../tutorial_data/bacteria_battle/bacteria_battle.md)
- **`brain_rot/`** (`brain_rot.xlsx`). Six cartoons appear in authored order,
  from the ban plan to the imagined Senate victory. The initial estimate and
  unanswered board precede `Student Template!F7` and `=F3-G3`. Earlier alt
  text and navigation leave the gap unanswered. Reflection 2 follows the
  signed +15.667 point gap. The pooled SD of 4.424 points gives Cohen's d of
  +3.541 pooled SDs. Reflections 4 and 5 ask for evidence about 11:30 AM and
  a recommendation grounded in observations made at 8 AM. Local path passes.
  [brain_rot.md](../../../tutorial_data/brain_rot/brain_rot.md)
- **`glowing_patient/`** (`glowing_patient.xlsx`). On `Side effects`, compute
  expected counts, category contributions, and chi-square of about 55.244
  with 4 degrees of freedom. E12 gives about `2.888E-11`. The scientific
  notation instructions survived the build. The final reflection distinguishes
  a distribution difference from a causal claim. Local reading path passes.
  [glowing_patient.md](../../../tutorial_data/glowing_patient/glowing_patient.md)
- **`rapid_test/`** (`rapid_test.xlsx`). The `Data` tab has 1,000 simulated
  patients. In `Practice`, the counts are 80 true positives, 10 false positives,
  20 false negatives, and 890 true negatives. A numeric scatter plot compares
  PPV and NPV at 1%, 10%, and 50% prevalence. Reflection 5 applies false
  negatives and NPV to Alex. Optional binary summaries and regression precede
  the final interpretation. Local reading path passes.
  [rapid_test.md](../../../tutorial_data/rapid_test/rapid_test.md)
