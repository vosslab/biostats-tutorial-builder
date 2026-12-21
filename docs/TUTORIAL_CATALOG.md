# Tutorial collection

These editable Markdown sources combine student instructions and starting workbook data.
Build one source from the repository root:

```bash
source source_me.sh && python3 make_tutorial.py build tutorial_data/babies/babies_1_z_test.md
```

The bundle appears in `tutorial_output/babies_1_z_test/` with DOCX, XLSX, PDF, and `validation.json`.
Use `--format docx,xlsx` to skip PDF conversion. Student answer cells start blank;
the instructions carry formulas and assignments. See [USAGE.md](USAGE.md) and
[AUTHORING_GUIDE.md](AUTHORING_GUIDE.md).

Pages publishes these lesson rows in catalog order. Each row links to a source under
`tutorial_data/` and includes a method and scientific question. By default, each lesson
gets its own workbook named after the source stem. A section with two or more lessons
can declare a shared workbook on its own line before the table using the format shown
in Dr. Caffeine. Use a unique, plain `.xlsx` filename.

## Babies and fried foods

The hospital scenarios teach comparisons against a national benchmark and between hospitals.

| Source | Method | Scientific question |
| --- | --- | --- |
| [babies_1_z_test.md](../tutorial_data/babies/babies_1_z_test.md) | One-sample Z; known population SD | Does mean birth weight differ from the national benchmark? |
| [babies_2_t_test.md](../tutorial_data/babies/babies_2_t_test.md) | One-sample t; estimated SD | Does mean birth weight differ when population SD is estimated? |
| [babies_3_two_sample_t_test.md](../tutorial_data/babies/babies_3_two_sample_t_test.md) | Welch two-sample t | Do the two hospitals have different mean birth weights? |

## Microbial diversity

The Busse Woods lessons analyze Shannon diversity indices with explicit directional tails.

| Source | Method | Scientific question |
| --- | --- | --- |
| [microbes_1_z_test.md](../tutorial_data/microbes/microbes_1_z_test.md) | One-sample Z | Does microbial diversity differ from the benchmark? |
| [microbes_2_t_test.md](../tutorial_data/microbes/microbes_2_t_test.md) | One-sample t | Does the sample support a difference in mean diversity? |
| [microbes_3_two_sample_t_test.md](../tutorial_data/microbes/microbes_3_two_sample_t_test.md) | Welch two-sample t | Do the samples differ in mean diversity? |
| [microbes_4_f_test.md](../tutorial_data/microbes/microbes_4_f_test.md) | Two-sample variance F test | Do the samples provide evidence of different variances? |
| [microbes_5_anova.md](../tutorial_data/microbes/microbes_5_anova.md) | One-way ANOVA; right-tail F probability | Do any groups differ in mean diversity? |

## Dr. Caffeine

The three Caffeine Parts use the same shared seven-tab workbook and release together.

Shared workbook: `Dr_Caffeines_All_Nighter_Academy_Student_Workbook.xlsx`

| Source | Method | Scientific question |
| --- | --- | --- |
| [caffeine_1_descriptive_statistics.md](../tutorial_data/caffeine/caffeine_1_descriptive_statistics.md) | Mean, median, sample SD | How do exam scores vary across sleep durations? |
| [caffeine_2_linear_regression.md](../tutorial_data/caffeine/caffeine_2_linear_regression.md) | Linear fit, prediction, two-tailed slope test | Can a linear model describe sleep and exam score? |
| [caffeine_3_quadratic_regression.md](../tutorial_data/caffeine/caffeine_3_quadratic_regression.md) | Quadratic fit, curvature test, model comparison | Does a curved model better describe sleep and exam score? |

Build their shared release with the three sources in order. The bundle contains one
`Dr_Caffeines_All_Nighter_Academy_Student_Workbook.xlsx`
and one DOCX/PDF pair for each source:

```bash
source source_me.sh && python3 make_tutorial.py build \
  tutorial_data/caffeine/caffeine_1_descriptive_statistics.md \
  tutorial_data/caffeine/caffeine_2_linear_regression.md \
  tutorial_data/caffeine/caffeine_3_quadratic_regression.md \
  --output-dir tutorial_output/caffeine_release \
  --workbook-name Dr_Caffeines_All_Nighter_Academy_Student_Workbook.xlsx
```

## Illustrative PETase calibration

| Source | Method | Scientific question |
| --- | --- | --- |
| [petase_1_linear_regression.md](../tutorial_data/petase/petase_1_linear_regression.md) | Bradford calibration and dilution correction | How can absorbance estimate protein concentration? |

This lesson uses **synthetic teaching data**.
It repairs a contaminated legacy lesson with a Bradford calibration, interpolation, dilution
correction, and recovered total protein estimates. It does not represent recovered experimental
measurements or establish PETase-specific protein abundance or enzyme activity.

## Dog and cat photos

| Source | Method | Scientific question |
| --- | --- | --- |
| [dog_cat_precision_recall.md](../tutorial_data/dog_cat/dog_cat_precision_recall.md) | Classification outcomes, precision, recall, sensitivity, specificity | How well does a photo search identify dogs and cats? |

The lesson uses synthetic photo-search data and introduces Type I and Type II errors.

## 2026 student group tutorials

Each tutorial builds its own lesson and workbook bundle. The lessons retain the student groups'
scenarios and artwork. Rapid Test generates 1,000 simulated patients from the group's four
outcome counts.

| Source | Method | Scientific question |
| --- | --- | --- |
| [bacteria_battle.md](../tutorial_data/bacteria_battle/bacteria_battle.md) | Truncated chart axes, absolute difference, and percent increase | How does a truncated axis change the impression of colony counts? |
| [brain_rot.md](../tutorial_data/brain_rot/brain_rot.md) | Pooled sample standard deviation and signed Cohen's d | How large and in which direction is the exam-score difference? |
| [glowing_patient.md](../tutorial_data/glowing_patient/glowing_patient.md) | Chi-square goodness-of-fit test | Do patient categories differ from the expected distribution? |
| [rapid_test.md](../tutorial_data/rapid_test/rapid_test.md) | Positive and negative predictive value across prevalence scenarios | How do prevalence and outcomes affect predictive values? |

## Validation evidence

Local build and review evidence is recorded in
[implementation_validation.md](active_plans/reports/implementation_validation.md),
[pdf_validation.md](active_plans/reports/pdf_validation.md), and
[calculation_validation.md](active_plans/reports/calculation_validation.md).
Independent numerical expectations are distinct from formula execution in Google Sheets;
live Google import, calculation, and link behavior remain unverified without observed results.
