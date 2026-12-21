# Dr. Maya's Rapid Test Lab: Can You Trust Your COVID-19 Test?

Welcome to Dr. Maya's Rapid Test Lab, where COVID-19 test kits are everywhere, patients are
waiting for answers, and not every test result tells the full story!

Dr. Maya is investigating the reliability of rapid COVID-19 antigen tests. Some patients who
test negative actually have COVID-19, while some who test positive are uninfected. Does a positive
result automatically mean someone has COVID-19? Can a negative result guarantee that someone
is uninfected?

In this tutorial, you'll help Dr. Maya answer these questions by calculating positive and negative
predictive values in Google Sheets. You'll also investigate how the prevalence of COVID-19 affects
the interpretation of test results. Grab your calculator, open Google Sheets, and let's solve this
mystery!

Dr. Maya is fictional. Adapted from a 2026 student group tutorial with its original illustration
and simulated outcome counts.

![Dr. Maya investigates the reliability of rapid COVID-19 antigen tests by recording results from test cassettes at her lab bench.](assets/dr_maya_rapid_test.webp)

You'll need the supplied workbook.

**rapid_test.xlsx**

**Research question.** How reliably do positive and negative rapid COVID-19 antigen test results
predict whether a person actually has COVID-19, and how does disease prevalence affect these
predictive values?

By the end of this tutorial, you should be able to:

- Identify true positives, false positives, true negatives, and false negatives.
- Calculate positive and negative predictive values using Google Sheets.
- Interpret predictive values in a biological context.
- Explain how disease prevalence affects PPV and NPV.
- Recognize the limitations of rapid COVID-19 antigen testing.

## Workbook

### Sheet: Data

| Repeat: Patient | Test result | COVID-19 present | COVID-19 absent |
| --- | --- | --- | --- |
| 80 | Positive | 1 | 0 |
| 10 | Positive | 0 | 1 |
| 20 | Negative | 1 | 0 |
| 890 | Negative | 0 | 1 |

- **Region A1:D1101:** source

### Sheet: Practice

| Rapid test result | COVID-19 present | COVID-19 absent | Total |
| --- | --- | --- | --- |
| Positive | | | |
| Negative | | | |
| Total | | | |

- **Region A1:D4:** calculation

#### At: A6

| Measure | Value |
| --- | --- |
| Positive predictive value (PPV) | |
| Negative predictive value (NPV) | |
| Sensitivity | |
| Specificity | |
| Prevalence | |
| Accuracy | |

- **Region A6:B12:** calculation

#### At: A14

| Population | Prevalence | PPV | NPV |
| --- | --- | --- | --- |
| A: Low | 0.01 | | |
| B: Moderate | 0.10 | | |
| C: High | 0.50 | | |

- **Region A14:D17:** calculation

#### At: F2

| Optional statistics review | Value |
| --- | --- |
| Sample mean | |
| Median | |
| Sample standard deviation | |
| Regression slope | |
| Regression intercept | |
| Predicted score (infected) | |
| Conventional slope standard error | |
| Residual degrees of freedom | |

- **Region F2:G10:** calculation

### Reflection Questions

1. If a person receives a negative rapid COVID-19 test result, does that necessarily mean they do not have COVID-19? Explain your prediction.
2. Which predictive value is higher, PPV or NPV? Interpret both values using the groups of people in their denominators.
3. What is prevalence? What is sensitivity? What is specificity? Identify the group in the denominator for each.
4. How do PPV and NPV change from 1% to 50% prevalence? Use your results to explain how the same test can give different predictive values.
5. Is Alex correct? Use the false negatives in your table and the NPV on your graph to explain your reasoning.
6. What is the mean of the coded results? What does it tell you about the fraction of patients who tested positive?
7. What is the median of the coded results? How can you tell which result is more common?
8. What is the sample standard deviation of the coded results?

## Tutorial

### Part: Positive and negative predictive values

- **Worksheet:** Practice

#### Step: Set up your Google Sheet

1. Open **rapid_test.xlsx** in Google Sheets and select **File > Make a copy**.
2. Name your copy **Dr. Maya's Rapid Test Lab - Your Name - Date**.
3. Open the **Data** tab. Each row has one simulated patient's rapid test result and a reference
   classification of that patient's infection status.

Rapid COVID-19 antigen tests detect proteins from SARS-CoV-2, the virus that causes COVID-19.
These tests provide results quickly. The amount of antigen in the sample, when the test is taken,
and how the sample is collected can affect the result.

**Pause and predict.**

**Reflection 1:** If a person receives a negative rapid COVID-19 test result, does that necessarily mean they do not have COVID-19? Explain your prediction. Write your answer in the Reflection Questions tab.

Type each response in the cell labeled **answer here** below its question.

#### Step: Identify the four possible test outcomes

##### Substep: Examine Dr. Maya's data

Dr. Maya compared rapid test results with the reference infection status for 1,000 simulated
patients. In column B, **Positive** and **Negative** are what the test reported. In column C, a 1
means COVID-19 was present, and in column D, a 1 means it was absent.

Look up these four patients on the **Data** tab. The row number is one greater than the
patient number because row 1 contains headers.

| Patient | Outcome | What happened |
| --- | --- | --- |
| 0015 | True positive (TP) | The patient has COVID-19 and tests positive. |
| 0093 | False positive (FP) | The patient does not have COVID-19 but tests positive. |
| 0002 | False negative (FN) | The patient has COVID-19 but tests negative. |
| 0001 | True negative (TN) | The patient does not have COVID-19 and tests negative. |

##### Substep: Count the outcomes

Click **Practice**. The table in A1:D4 pairs each test result (rows) with the reference infection
status (columns). Use `COUNTIFS` to count rows that meet both conditions. In `Data!B2:B1101`,
`Data` is the tab name and `!` separates the name from the range. The ranges extend through
row 1101 to accommodate 100 additional records. A blank result matches neither test outcome.

Enter each formula starting with the equals sign, then press Enter.

1. Count true positives. In B2, enter:
   [`=COUNTIFS(Data!B2:B1101,"Positive",Data!C2:C1101,1)`](enter:B2)
2. Count false positives. In C2, enter:
   [`=COUNTIFS(Data!B2:B1101,"Positive",Data!D2:D1101,1)`](enter:C2)
3. Count false negatives. In B3, enter:
   [`=COUNTIFS(Data!B2:B1101,"Negative",Data!C2:C1101,1)`](enter:B3)
4. Count true negatives. In C3, enter:
   [`=COUNTIFS(Data!B2:B1101,"Negative",Data!D2:D1101,1)`](enter:C3)

##### Substep: Add row and column totals

1. Count everyone who tested positive. In D2, enter:
   [`=B2+C2`](enter:D2)
2. Count everyone who tested negative. In D3, enter:
   [`=B3+C3`](enter:D3)
3. Count everyone who had COVID-19. In B4, enter:
   [`=B2+B3`](enter:B4)
4. Count everyone who did not have COVID-19. In C4, enter:
   [`=C2+C3`](enter:C4)
5. Count the full sample. In D4, enter:
   [`=D2+D3`](enter:D4)

Check your work against Dr. Maya's simulated results below. Show zero decimal places in B2:D4.

| Rapid test result | COVID-19 present | COVID-19 absent | Total |
| --- | --- | --- | --- |
| Positive | 80 true positives | 10 false positives | 90 |
| Negative | 20 false negatives | 890 true negatives | 910 |
| Total | 100 | 900 | 1,000 |

#### Step: Calculate positive and negative predictive values

##### Substep: Positive predictive value

**Positive predictive value (PPV)** measures the probability that a person has the disease given
a positive test result. In simpler terms, if you test positive, how likely is it that you actually
have COVID-19?

1. In the **Positive** row, find the true positives in B2 and everyone who tested positive in D2.
2. Divide true positives by all positive results. In B7, enter:
   [`=B2/D2`](enter:B7)

##### Substep: Negative predictive value

**Negative predictive value (NPV)** measures the probability that a person does not have the disease
given a negative test result. If you test negative, how likely is it that you actually do not
have COVID-19?

1. In the **Negative** row, find the true negatives in C3 and everyone who tested negative in D3.
2. Divide true negatives by all negative results. In B8, enter:
   [`=C3/D3`](enter:B8)

#### Step: Interpret predictive values

Okay, now we have our proportions, but what do they actually mean? Select B7:B8, click the percent
button (%), and show two decimal places. For example, a PPV of 85% means that roughly 85 of every
100 people who tested positive in that population actually had the disease. An NPV of 95% means
roughly 95 of every 100 people who tested negative were uninfected.

**Reflection 2:** Which predictive value is higher, PPV or NPV? Interpret both values using the groups of people in their denominators. Write your answer in the Reflection Questions tab.

Check your calculations. Dr. Maya's data give a PPV of **88.89%** (80 out of 90) and an NPV of
**97.80%** (890 out of 910). If your answers differ, double-check which patients belong in each
denominator. Then [revisit your prediction](#step-set-up-your-google-sheet). How many patients
tested negative and still had COVID-19?

#### Step: Explore the effect of disease prevalence

Dr. Maya has discovered something interesting. The same test can produce different predictive
values depending on how common COVID-19 is in the population. How is this possible if we are
using the same test?

##### Substep: Calculate sensitivity, specificity, prevalence, and accuracy

This time, start with the columns for infection status. For sensitivity, consider only the
patients with COVID-19. For specificity, consider only the patients without it.

1. **Sensitivity** is the fraction of infected patients who test positive. In B9, enter:
   [`=B2/B4`](enter:B9)
2. **Specificity** is the fraction of uninfected patients who test negative. In B10, enter:
   [`=C3/C4`](enter:B10)
3. **Prevalence** is the fraction of all patients who are infected. In B11, enter:
   [`=B4/D4`](enter:B11)
4. **Accuracy** is the fraction of all results that agree with the reference infection status. In B12, enter:
   [`=(B2+C3)/D4`](enter:B12)

Format B9:B12 as percentages with two decimal places. You should get 80.00% sensitivity, 98.89%
specificity, 10.00% prevalence, and 97.00% accuracy.

**Reflection 3:** What is prevalence? What is sensitivity? What is specificity? Identify the group in the denominator for each. Write your answer in the Reflection Questions tab.

##### Substep: Predict what happens when prevalence changes

Dr. Maya wants to compare three hypothetical populations with COVID-19 prevalences of 1%, 10%,
and 50%. Assume the test behaves the same way in all three. We'll keep sensitivity and specificity
at the values calculated from the simulated sample. Use the cells for these values so your
calculations use their full precision.

Imagine COVID-19 becomes more common. More people are infected, so there are more opportunities
for true positives. Fewer people are uninfected, so there are fewer opportunities for false
positives. What will that do to the fraction of positive results that are true positives?
Now make a prediction for NPV as well.

##### Substep: Compare three populations

In each formula, multiply how common each infection status is by the fraction of people in
that group who receive the relevant test result. For example, prevalence times sensitivity gives
the fraction of the whole population who both have COVID-19 and test positive. Adding the
fraction with false positives gives the fraction who test positive altogether.

1. Divide the expected true-positive fraction by the expected positive fraction. In C15, enter:
   [`=$B$9*B15/($B$9*B15+(1-$B$10)*(1-B15))`](enter:C15)
2. Divide the expected true-negative fraction by the expected negative fraction. In D15, enter:
   [`=$B$10*(1-B15)/($B$10*(1-B15)+(1-$B$9)*B15)`](enter:D15)
3. [Fill `C15` down through `C17`](fill:C15:C17).
4. [Fill `D15` down through `D17`](fill:D15:D17).
5. Format B15:D17 as percentages with two decimal places.

The dollar signs in `$B$9` and `$B$10` keep sensitivity and specificity fixed when the
formulas fill down. The reference to B15 changes with each row to use that population's
prevalence. The 10% row should match Dr. Maya's original PPV and NPV.

Try changing B15 from 1% to 5%. Do the predictive values move in the directions you predicted?
Restore B15 to 1% when you're done.

#### Step: Visualize the results

1. On **Practice**, select B14:D17, including the headings.
2. Choose **Insert > Chart** and select **Scatter chart**. This keeps 1%, 10%, and 50% spaced
   according to their numerical values.
3. Use **Prevalence** for the horizontal axis and **PPV** and **NPV** as separate series.
4. Title your chart **Effect of COVID-19 Prevalence on Predictive Values**. Label the horizontal
   axis **COVID-19 Prevalence (%)** and the vertical axis **Predictive Value (%)**.

Look at the graph you created. What patterns do you notice?

**Reflection 4:** How do PPV and NPV change from 1% to 50% prevalence? Use your results to explain how the same test can give different predictive values. Write your answer in the Reflection Questions tab.

#### Step: Interpret results and make a decision

Dr. Maya has successfully analyzed her rapid COVID-19 testing data, but she needs your help
making one final decision.

A patient named Alex recently attended a large gathering where several people tested positive
for COVID-19. Alex develops symptoms but receives a negative rapid antigen test result.

Alex believes that the negative result means there is no possibility of having COVID-19.

**Reflection 5:** Is Alex correct? Use the false negatives in your table and the NPV on your graph to explain your reasoning. Write your answer in the Reflection Questions tab.

#### Step: Review familiar statistics (optional)

##### Substep: Describe the coded test results

Let's apply a few statistical techniques from class. Code each positive test result as 1 and
each negative result as 0. You can calculate the mean, median, and sample standard deviation
from the counts you already have.

1. The **sample mean** is the sum of the 1s and 0s divided by the sample size. In G3, enter:
   [`=D2/D4`](enter:G3)
2. The **median** is 1 if positive results outnumber negatives, 0 if negatives outnumber positives, and 0.5 if the counts tie. In G4, enter:
   [`=IF(D2>D3,1,IF(D2=D3,0.5,0))`](enter:G4)
3. Calculate the **sample standard deviation** from the counts of 1s and 0s, with a sample variance denominator of N minus 1. In G5, enter:
   [`=SQRT(D2*D3/(D4*(D4-1)))`](enter:G5)

**Reflection 6:** What is the mean of the coded results? What does it tell you about the fraction of patients who tested positive? Write your answer in the Reflection Questions tab.

**Reflection 7:** What is the median of the coded results? How can you tell which result is more common? Write your answer in the Reflection Questions tab.

**Reflection 8:** What is the sample standard deviation of the coded results? Write your answer in the Reflection Questions tab.

##### Substep: Relate test results to infection status

Fit a line to the coded test result using infection status as the predictor (1 for infected,
0 for uninfected). With just two predictor values, the line fits the fraction testing positive in
each group. The slope is the difference between those two fractions.

1. For the **slope**, subtract the positive fraction for uninfected patients from the positive fraction for infected patients. In G6, enter:
   [`=B9-C2/C4`](enter:G6)
2. For the **intercept**, calculate the positive fraction for uninfected patients, where the predictor is 0. In G7, enter:
   [`=C2/C4`](enter:G7)
3. For the **predicted score** for infected patients, add the intercept and slope, since the predictor is 1. In G8, enter:
   [`=G7+G6`](enter:G8)
4. Calculate the **conventional slope standard error**. In G9, enter:
   [`=SQRT((B2*B3/B4+C2*C3/C4)/(D4-2)*(1/B4+1/C4))`](enter:G9)
5. For the **residual degrees of freedom**, subtract two because you fit an intercept and a slope. In G10, enter:
   [`=D4-2`](enter:G10)

The slope is about **0.789**, and the conventional slope standard error is about **0.017**.
That standard error formula assumes equal error variance in the two groups. Here, for a binary
outcome, the variance depends on how often each group tests positive, so the equal-variance
assumption does not hold. Use this number to check the calculation only.

#### Step: Solve Dr. Maya's mystery

With sensitivity and specificity held constant, PPV rises and NPV falls as prevalence
increases. In real testing, performance can also vary with factors such as timing and sample
collection. Dr. Maya's patients and results are simulated for this exploration.

Congratulations! You've helped Dr. Maya solve her mystery by applying biostatistical concepts
to understand and interpret diagnostic test results. Save your copy with your formulas and
reflection answers.

**References**

- Centers for Disease Control and Prevention. [Screening for HIV: Student's guide](https://www.cdc.gov/eis/downloads/xscreening-hiv-student-871-703.pdf#page=12).
- The Pennsylvania State University. [STAT 415: Simple linear regression](https://online.stat.psu.edu/stat415/Lesson12).
- U.S. Food and Drug Administration. [Understanding at-home COVID-19 antigen diagnostic test results](https://www.fda.gov/medical-devices/coronavirus-covid-19-and-medical-devices/understanding-home-otc-covid-19-antigen-diagnostic-test-results).
