# Finding your pug in a photo library

You ask a photo app to find pictures of your pug and leave out pictures of your Persian cat. The
two animals can confuse an image model: both have round faces and large eyes, but their features
and coat textures differ. In this synthetic audit, the app finds your Persian cat when it should
find your pug (a false positive), and misses some pictures of your pug (false negatives). A careful
human review provides the true animal.

The positive class is a photo that truly shows **your pug**. The negative class is a photo that
truly shows **your Persian cat**. Assume these are the only two classes and that each photo shows
one animal. A `Dog` label means the app selected the photo as a pug result; a `Cat` label means it
left the photo out of the pug results.

## Workbook

### Sheet: Dog and cat photos

| Photo ID | App label | Verified animal |
| --- | --- | --- |
| 1 | Dog | Dog |
| 2 | Dog | Dog |
| 3 | Dog | Dog |
| 4 | Dog | Dog |
| 5 | Dog | Dog |
| 6 | Dog | Dog |
| 7 | Dog | Dog |
| 8 | Dog | Dog |
| 9 | Dog | Dog |
| 10 | Dog | Dog |
| 11 | Dog | Dog |
| 12 | Dog | Dog |
| 13 | Dog | Dog |
| 14 | Dog | Dog |
| 15 | Dog | Dog |
| 16 | Dog | Dog |
| 17 | Dog | Dog |
| 18 | Dog | Dog |
| 19 | Dog | Cat |
| 20 | Dog | Cat |
| 21 | Dog | Cat |
| 22 | Dog | Cat |
| 23 | Dog | Cat |
| 24 | Dog | Cat |
| 25 | Cat | Dog |
| 26 | Cat | Dog |
| 27 | Cat | Cat |
| 28 | Cat | Cat |
| 29 | Cat | Cat |
| 30 | Cat | Cat |
| 31 | Cat | Cat |
| 32 | Cat | Cat |
| 33 | Cat | Cat |
| 34 | Cat | Cat |
| 35 | Cat | Cat |
| 36 | Cat | Cat |
| 37 | Cat | Cat |
| 38 | Cat | Cat |
| 39 | Cat | Cat |
| 40 | Cat | Cat |
| 41 | Cat | Cat |
| 42 | Cat | Cat |
| 43 | Cat | Cat |
| 44 | Cat | Cat |
| 45 | Cat | Cat |
| 46 | Cat | Cat |
| 47 | Cat | Cat |
| 48 | Cat | Cat |
| 49 | Cat | Cat |
| 50 | Cat | Cat |
| 51 | Cat | Cat |
| 52 | Cat | Cat |
| 53 | Cat | Cat |
| 54 | Cat | Cat |
| 55 | Cat | Cat |
| 56 | Cat | Cat |
| 57 | Cat | Cat |
| 58 | Cat | Cat |
| 59 | Cat | Cat |
| 60 | Cat | Cat |
| 61 | Cat | Cat |
| 62 | Cat | Cat |
| 63 | Cat | Cat |
| 64 | Cat | Cat |
| 65 | Cat | Cat |
| 66 | Cat | Cat |
| 67 | Cat | Cat |
| 68 | Cat | Cat |
| 69 | Cat | Cat |
| 70 | Cat | Cat |
| 71 | Cat | Cat |
| 72 | Cat | Cat |
| 73 | Cat | Cat |
| 74 | Cat | Cat |
| 75 | Cat | Cat |
| 76 | Cat | Cat |
| 77 | Cat | Cat |
| 78 | Cat | Cat |
| 79 | Cat | Cat |
| 80 | Cat | Cat |
| 81 | Cat | Cat |
| 82 | Cat | Cat |
| 83 | Cat | Cat |
| 84 | Cat | Cat |
| 85 | Cat | Cat |
| 86 | Cat | Cat |
| 87 | Cat | Cat |
| 88 | Cat | Cat |
| 89 | Cat | Cat |
| 90 | Cat | Cat |
| 91 | Cat | Cat |
| 92 | Cat | Cat |
| 93 | Cat | Cat |
| 94 | Cat | Cat |
| 95 | Cat | Cat |
| 96 | Cat | Cat |
| 97 | Cat | Cat |
| 98 | Cat | Cat |
| 99 | Cat | Cat |
| 100 | Cat | Cat |

- **Region A1:C201:** source

#### At: E1

| Count or measure | Student calculation |
| --- | --- |

- **Region E1:F13:** calculation

#### At: H1

| Measure | What question does it answer? |
| --- | --- |

- **Region H1:I5:** interpretation

#### At: H8

| Hypothesis-test analogy | Meaning |
| --- | --- |

- **Region H8:I16:** interpretation

### Reflection Questions

1. You want to find every photo of your dog. Which measure, recall/sensitivity or precision, best describes the feature that matters most? Explain using true positives and false negatives.
2. You use the classifier to choose photos for a short human review. Which measure estimates how often a `Dog` label actually shows your dog? Explain.
3. Describe one way a stricter classifier could improve specificity while making recall/sensitivity worse. What pattern of false positives and false negatives would change?
4. Explain why the false-positive rate from this audit estimates a conditional classification rate but is not automatically the formal Type I error probability, &alpha;.
5. The app selected 24 photos, and 6 of them showed your Persian cat. What question does 6 / 24 = 25% answer? Why is it not the false-positive rate?

## Tutorial

### Part: Classify photo-search results

- **Worksheet:** Dog and cat photos

#### Step: Inspect the synthetic audit

Column B gives the app's label and column C gives the verified animal. Every photo falls in
exactly one of these four outcomes:

| Classifier label | Verified animal | Outcome |
| --- | --- | --- |
| Dog | Dog | True positive (TP) |
| Dog | Cat | False positive (FP) |
| Cat | Dog | False negative (FN) |
| Cat | Cat | True negative (TN) |

A positive outcome means that the app labels the photo `Dog`; a negative outcome means that it
labels it `Cat`. In this audit, 20 of 100 photos truly show your pug, so the positive-class
prevalence is 20 / 100, or 20%. Precision can change when prevalence changes because it begins
with the app's `Dog` labels. Recall/sensitivity and specificity condition on the verified pug and
Persian cat groups.

#### Step: Count the four outcomes

`COUNTIFS` counts a row only when both conditions are true. These formulas include rows 2 through
201, so you can add audited photos without editing them.

1. In cell E2, enter [True positives (TP)](label:E2).
2. In cell F2, enter [`=COUNTIFS(B2:B201,"Dog",C2:C201,"Dog")`](enter:F2).
3. In cell E3, enter [False positives (FP)](label:E3).
4. In cell F3, enter [`=COUNTIFS(B2:B201,"Dog",C2:C201,"Cat")`](enter:F3).
5. In cell E4, enter [False negatives (FN)](label:E4).
6. In cell F4, enter [`=COUNTIFS(B2:B201,"Cat",C2:C201,"Dog")`](enter:F4).
7. In cell E5, enter [True negatives (TN)](label:E5).
8. In cell F5, enter [`=COUNTIFS(B2:B201,"Cat",C2:C201,"Cat")`](enter:F5).

The counts should be TP = 18, FP = 6, FN = 2, and TN = 74.

Arrange the same counts by the app's result and the verified animal:

| App result | Actually your pug | Actually your Persian cat | Total |
| --- | --- | --- | --- |
| Selected | 18 true positives | 6 false positives | 24 |
| Skipped | 2 false negatives | 74 true negatives | 76 |
| Total | 20 | 80 | 100 |

#### Step: Calculate precision, recall, and specificity

Precision and recall ask different questions about the same 18 true-positive pug photos. Precision
begins with the app's `Dog` labels: "Of the selected photos, how many really show my pug?" Recall,
also called sensitivity, begins with the verified pug photos: "Of the pug photos, how many did the
app find?" Specificity begins with verified Persian cat photos: "Of the cat photos, how many did
the app leave out of the pug results?"

1. In cell E7, enter [Precision](label:E7).
2. In cell F7, enter [`=F2/(F2+F3)`](enter:F7).
3. In cell E8, enter [Recall (sensitivity)](label:E8).
4. In cell F8, enter [`=F2/(F2+F4)`](enter:F8).
5. In cell E9, enter [Specificity](label:E9).
6. In cell F9, enter [`=F5/(F5+F3)`](enter:F9).
7. Format F7:F9 as percentages with no more than one decimal place.

The values are precision = 18 / (18 + 6) = 75%, recall/sensitivity = 18 / (18 + 2) = 90%, and
specificity = 74 / (74 + 6) = 92.5%.

#### Step: Calculate the four conditional rates

TPR and FNR both condition on verified dog photos, so their denominator is TP + FN. TNR and FPR
both condition on verified cat photos, so their denominator is TN + FP. Thus TPR + FNR = 1 and
TNR + FPR = 1.

1. In cell E10, enter [False-positive rate (FPR)](label:E10).
2. In cell F10, enter [`=F3/(F3+F5)`](enter:F10).
3. In cell E11, enter [False-negative rate (FNR)](label:E11).
4. In cell F11, enter [`=F4/(F2+F4)`](enter:F11).
5. In cell E12, enter [True-positive rate (TPR)](label:E12).
6. In cell F12, enter [`=F2/(F2+F4)`](enter:F12).
7. In cell E13, enter [True-negative rate (TNR)](label:E13).
8. In cell F13, enter [`=F5/(F3+F5)`](enter:F13).
9. Format F10:F13 as percentages with no more than one decimal place.

The values are FPR = 6 / 80 = 7.5%, FNR = 2 / 20 = 10%, TPR = 18 / 20 = 90%, and
TNR = 74 / 80 = 92.5%. TPR is recall/sensitivity, and TNR is specificity; the different names
make their conditional groups explicit.

#### Step: Compare the metric questions

1. In cell H2, enter [Precision](label:H2).
2. In cell I2, enter [Among `Dog` labels, how many truly show your dog?](enter:I2).
3. In cell H3, enter [Recall (sensitivity)](label:H3).
4. In cell I3, enter [Among true dog photos, how many receive a `Dog` label?](enter:I3).
5. In cell H4, enter [Specificity](label:H4).
6. In cell I4, enter [Among true cat photos, how many receive a `Cat` label?](enter:I4).

#### Step: Relate classification to Type I and Type II errors

This is a diagnostic classification exercise: the observed rates estimate how this classifier
performed in this audit. A formal hypothesis test instead specifies a decision rule and studies
long-run error probabilities. The following is an analogy, not a claim that this audit is a formal
hypothesis test.

Let H<sub>0</sub>, the **null hypothesis**, be "this photo shows your Persian cat." Let
H<sub>a</sub>, the **alternative hypothesis**, be "this photo shows your pug." A `Dog` label acts
like rejecting H<sub>0</sub>; a `Cat` label acts like failing to reject H<sub>0</sub>. A `Cat`
label does not prove H<sub>0</sub>.

A Type I error rejects a true null hypothesis. In this analogy, it is a false positive: the app
selects a Persian cat as if it were your pug. A Type II error fails to reject a false null
hypothesis. In this analogy, it is a false negative: the app misses a photo of your pug.
Alpha is a chosen significance level, an upper bound or target for Type I error probability under
H<sub>0</sub>, not necessarily the actual probability. Beta is the Type II error probability for a
specified alternative hypothesis; it depends on the specified alternative and decision rule.

1. In cell H9, enter [Null hypothesis (H0)](label:H9).
2. In cell I9, enter [This photo shows your Persian cat.](enter:I9).
3. In cell H10, enter [Alternative hypothesis (Ha)](label:H10).
4. In cell I10, enter [This photo shows your pug.](enter:I10).
5. In cell H11, enter [Type I error analogy](label:H11).
6. In cell I11, enter [A false positive: reject true H0 when the photo truly shows your Persian cat.](enter:I11).
7. In cell H12, enter [Type II error analogy](label:H12).
8. In cell I12, enter [A false negative: fail to reject false H0 when the photo truly shows your pug.](enter:I12).
9. In cell H13, enter [Observed false-positive rate](label:H13).
10. In cell I13, enter [FP / (FP + TN): this audit's estimate of P(Dog label | true Persian cat).](enter:I13).
11. In cell H14, enter [Observed false-negative rate](label:H14).
12. In cell I14, enter [FN / (TP + FN): this audit's estimate of P(Cat label | true pug).](enter:I14).
13. In cell H15, enter [Formal alpha](label:H15).
14. In cell I15, enter [A chosen significance level for Type I errors under H0.](enter:I15).
15. In cell H16, enter [Formal beta](label:H16).
16. In cell I16, enter [A Type II error probability for a specified alternative and decision rule.](enter:I16).

The observed FPR is not automatically &alpha;, and the observed FNR is not automatically &beta;.
They are sample estimates of conditional classification rates, not formal error probabilities.

#### Step: Test a stricter classifier

For practice, change two `Dog` labels in column B to `Cat`, then recalculate the measures. If a
changed row truly shows your dog, it changes from TP to FN. If it truly shows your cat, it changes
from FP to TN.

**Reflection 1:** You want to find every photo of your dog. Which measure, recall/sensitivity or precision, best describes the feature that matters most? Explain using true positives and false negatives. Write your answer in the Reflection Questions tab.

**Reflection 2:** You use the classifier to choose photos for a short human review. Which measure estimates how often a `Dog` label actually shows your dog? Explain. Write your answer in the Reflection Questions tab.

**Reflection 3:** Describe one way a stricter classifier could improve specificity while making recall/sensitivity worse. What pattern of false positives and false negatives would change? Write your answer in the Reflection Questions tab.

**Reflection 4:** Explain why the false-positive rate from this audit estimates a conditional classification rate but is not automatically the formal Type I error probability, &alpha;. Write your answer in the Reflection Questions tab.

**Reflection 5:** The app selected 24 photos, and 6 of them showed your Persian cat. What question does 6 / 24 = 25% answer? Why is it not the false-positive rate? Write your answer in the Reflection Questions tab.
