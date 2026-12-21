# The case of the glowing patient: A chi-square goodness-of-fit tutorial

In this fictional case, Dr. Green has a mystery she wants to solve. A friend recently started
taking a new medication called cetirizine. Researchers reported the common side effects during
clinical testing. But Dr. Green's friend has noticed some very odd side effects. She appears to
be developing gills, and her skin has a subtle green glow. These strange symptoms were never
reported in the original clinical study!

Concerned, Dr. Green gathers reports from 100 people taking the medication. Can a chi-square
goodness-of-fit test tell her whether their side-effect distribution differs from the original
study, or does her friend just have a bizarre case of the green glowing gills?

The expected proportions and observed counts in this exercise are simulated.

Adapted from a tutorial by a 2026 student group.

![Cetirizine tablets in Dr. Green's fictional case](assets/cetirizine_pack.webp)

You'll need the student workbook for this investigation.

**glowing_patient.xlsx**

## Workbook

### Sheet: Side effects

| Side effect | Expected proportion | Expected frequency | Observed frequency | Chi-square contribution |
| --- | --- | --- | --- | --- |
| Dry mouth | 0.25 |  | 18 |  |
| Headaches | 0.42 |  | 33 |  |
| Nausea | 0.18 |  | 17 |  |
| Feeling dizzy | 0.10 |  | 11 |  |
| Other/unusual | 0.05 |  | 21 |  |
| Total | `=SUM(B2:B6)` |  | `=SUM(D2:D6)` |  |

#### At: D9

| Result | Value |
| --- | --- |
| Chi-square statistic |  |
| Degrees of freedom |  |
| P-value |  |

### Reflection Questions

1. Which side-effect category contributes most to the chi-square statistic, and how can you tell?
2. What assumptions should you check before interpreting the test?
3. What does the test suggest about the two distributions? What can this result not tell us about the medication?

## Tutorial

### Part: Investigate the side-effect reports

- **Worksheet:** Side effects

A **chi-square goodness-of-fit test** checks whether the observed frequencies of a categorical
variable match an expected distribution. Here, the expected proportions represent the original
clinical study and the observed counts represent Dr. Green's new group. Biologists can use this
test to examine whether observed patterns match expected distributions.

Set the significance level to **0.05**. The null hypothesis, **H<sub>0</sub>**, is that the new group's
side-effect distribution is consistent with the original distribution. The alternative hypothesis,
**H<sub>a</sub>**, is that the distributions differ.

#### Step: Prepare the data

1. Open **glowing_patient.xlsx** in Google Sheets. Choose **File > Make a copy** and add your name
   and the date to the copy's name.
2. Click the **Side effects** tab. Find the expected proportions in column B and the observed
   counts in column D.

For each reflection, click the **Reflection Questions** tab and type your response in the cell
marked **answer here** beneath the matching question. Click **Side effects** to return to your
calculations.

#### Step: Calculate expected frequencies

The original clinical study gives expected proportions for each side effect. Convert them to
expected frequencies (counts) by multiplying the total sample size, $N$, by the expected
proportion, $p$, for each category. The expected frequency is $E = N \times p$.

1. In cell **C2**, enter this formula.
   [`=SUM($D$2:$D$6)*B2`](enter:C2)
2. To [fill C2:C6](fill:C2:C6), click **C2** and drag the small blue fill handle at the lower-right
   corner of the selected cell down to **C6**. The dollar signs keep `$D$2:$D$6` fixed so every
   row uses the same total. The reference `B2` changes to `B3`, `B4`, and so on to use each
   row's expected proportion.
3. Confirm the expected counts sum to 100, the same as the observed total in **D7**. Your expected
   counts should be 25, 42, 18, 10, and 5.

#### Step: Calculate category contributions

Each row shows how much that side effect contributes to the overall chi-square statistic.
Subtract the expected frequency from the observed frequency, square the difference, and divide
by the expected frequency. The expected count determines how much a given gap contributes.

1. In cell **E2**, enter this formula.
   [`=(D2-C2)^2/C2`](enter:E2)
2. [Fill E2:E6](fill:E2:E6) by dragging the fill handle from **E2** down to **E6**.
3. Compare the five contributions in column E.

**Reflection 1:** Which side-effect category contributes most to the chi-square statistic, and how can you tell? Write your answer in the Reflection Questions tab.

#### Step: Calculate the test results

The chi-square statistic is the sum of the category contributions. The degrees of freedom for
this goodness-of-fit test are the number of categories minus one. With five categories, there
are four degrees of freedom.

1. To calculate the chi-square statistic, enter this formula in **E10**.
   [`=SUM(E2:E6)`](enter:E10)
2. To calculate the degrees of freedom, enter this formula in **E11**.
   [`=COUNTA(A2:A6)-1`](enter:E11)
3. To calculate the right-tail p-value, enter this formula in **E12**.
   [`=CHISQ.DIST.RT(E10,E11)`](enter:E12)
4. Select **E12** and choose **Format > Number > Scientific**. If the original display showed
   zero, the value was too small to see in ordinary decimal notation. Use **Increase decimal
   places** in the toolbar until the number before the exponent shows at least three decimal
   places.

Check for a chi-square statistic of about **55.244**, **4** degrees of freedom, and a p-value of
about **2.888E-11**.

#### Step: Check the assumptions

Before interpreting the results, keep these checks in mind.

- Each person contributes one independent observation and belongs to exactly one category.
- Each expected count should be at least 5. Here, the smallest expected count is 5.
- The two studies used comparable patient groups, side-effect definitions, and observation periods.

**Reflection 2:** What assumptions should you check before interpreting the test? Write your answer in the Reflection Questions tab.

#### Step: Solve what you can

Compare your p-value with **0.05**. If it is 0.05 or less, reject the null hypothesis. If it is
greater than 0.05, fail to reject the null hypothesis. Dr. Green needs your help interpreting
the result. In your response, report the chi-square statistic, degrees of freedom, and p-value.
Then explain your decision about the null hypothesis and what it tells Dr. Green.

**Reflection 3:** What does the test suggest about the two distributions? What can this result not tell us about the medication? Write your answer in the Reflection Questions tab.

A difference in side-effect distributions can't tell Dr. Green whether cetirizine caused the
unusual symptoms. Further research would be needed to find their cause. Until then, the mystery
of the green glowing skin and developing gills is far from solved. Dr. Green still has a
mystery on her hands!
