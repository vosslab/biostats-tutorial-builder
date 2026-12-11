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
| 3 | Dog | Cat |
| 4 | Cat | Cat |
| 5 | Dog | Dog |
| 6 | Cat | Cat |
| 7 | Cat | Dog |
| 8 | Dog | Dog |
| 9 | Cat | Cat |
| 10 | Dog | Cat |
| 11 | Cat | Dog |
| 12 | Cat | Cat |
| 13 | Cat | Dog |
| 14 | Cat | Cat |
| 15 | Cat | Dog |
| 16 | Dog | Dog |
| 17 | Cat | Cat |
| 18 | Dog | Dog |
| 19 | Cat | Cat |
| 20 | Cat | Cat |
| 21 | Cat | Cat |
| 22 | Cat | Cat |
| 23 | Cat | Cat |
| 24 | Cat | Cat |
| 25 | Cat | Cat |
| 26 | Cat | Cat |
| 27 | Cat | Cat |
| 28 | Cat | Cat |
| 29 | Cat | Cat |
| 30 | Cat | Cat |

- **Region A1:C101:** source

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

- **Region H8:I14:** interpretation

### Reflection Questions

1. You want to find every photo of your dog. Which measure, recall/sensitivity or precision, best describes the feature that matters most? Explain using true positives and false negatives.
2. You use the classifier to choose photos for a short human review. Which measure estimates how often a `Dog` label actually shows your dog? Explain.
3. Describe one way a stricter classifier could improve specificity while making recall/sensitivity worse. What pattern of false positives and false negatives would change?
4. Explain why the false-positive rate from this audit estimates a conditional classification rate but is not automatically the formal Type I error probability, &alpha;.

## Tutorial

### Part: Classify photo-search results

- **Worksheet:** Dog and cat photos

#### Step: Inspect the synthetic audit

Column B gives the classifier's label and column C gives the verified animal. Every photo falls in
exactly one of these four outcomes:

| Classifier label | Verified animal | Outcome |
| --- | --- | --- |
| Dog | Dog | True positive (TP) |
| Dog | Cat | False positive (FP) |
| Cat | Dog | False negative (FN) |
| Cat | Cat | True negative (TN) |

In this audit, 10 of 30 photos truly show your dog, so the positive-class prevalence is 10 / 30,
or 33.3%. Precision can change when prevalence changes because it begins with `Dog` labels.
Recall/sensitivity and specificity condition on the verified dog and verified cat groups.

#### Step: Count the four outcomes

`COUNTIFS` counts a row only when both conditions are true. These formulas include rows 2 through
101, so you can add audited photos without editing them.

1. In cell E2, enter [True positives (TP)](label:E2).
2. In cell F2, enter [`=COUNTIFS(B2:B101,"Dog",C2:C101,"Dog")`](enter:F2).
3. In cell E3, enter [False positives (FP)](label:E3).
4. In cell F3, enter [`=COUNTIFS(B2:B101,"Dog",C2:C101,"Cat")`](enter:F3).
5. In cell E4, enter [False negatives (FN)](label:E4).
6. In cell F4, enter [`=COUNTIFS(B2:B101,"Cat",C2:C101,"Dog")`](enter:F4).
7. In cell E5, enter [True negatives (TN)](label:E5).
8. In cell F5, enter [`=COUNTIFS(B2:B101,"Cat",C2:C101,"Cat")`](enter:F5).

The counts should be TP = 6, FP = 2, FN = 4, and TN = 18.

#### Step: Calculate precision, recall, and specificity

Precision begins with the classifier's `Dog` labels: "When it says dog, how often is it right?"
Recall, also called sensitivity, begins with verified dog photos: "Of the dog photos, how many did
it find?" Specificity begins with verified cat photos: "Of the cat photos, how many did it leave
out of the dog results?"

1. In cell E7, enter [Precision](label:E7).
2. In cell F7, enter [`=F2/(F2+F3)`](enter:F7).
3. In cell E8, enter [Recall (sensitivity)](label:E8).
4. In cell F8, enter [`=F2/(F2+F4)`](enter:F8).
5. In cell E9, enter [Specificity](label:E9).
6. In cell F9, enter [`=F5/(F5+F3)`](enter:F9).
7. Format F7:F9 as percentages with no more than one decimal place.

The values are precision = 6 / (6 + 2) = 75%, recall/sensitivity = 6 / (6 + 4) = 60%, and
specificity = 18 / (18 + 2) = 90%.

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

The values are FPR = 10%, FNR = 40%, TPR = 60%, and TNR = 90%. TPR is recall/sensitivity, and
TNR is specificity; the different names make their conditional groups explicit.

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

Let H<sub>0</sub> be "this photo does not show your dog" (it shows your cat). A `Dog` label acts
like rejecting H<sub>0</sub>; a `Cat` label acts like failing to reject H<sub>0</sub>. A `Cat`
label does not prove H<sub>0</sub>.

1. In cell H9, enter [Type I error analogy](label:H9).
2. In cell I9, enter [A false positive: reject H0 when the photo truly shows your cat.](enter:I9).
3. In cell H10, enter [Type II error analogy](label:H10).
4. In cell I10, enter [A false negative: fail to reject false H0 when the photo truly shows your dog.](enter:I10).
5. In cell H11, enter [Observed false-positive rate](label:H11).
6. In cell I11, enter [FP / (FP + TN): this audit's estimate of P(Dog label | true cat).](enter:I11).
7. In cell H12, enter [Observed false-negative rate](label:H12).
8. In cell I12, enter [FN / (TP + FN): this audit's estimate of P(Cat label | true dog).](enter:I12).
9. In cell H13, enter [Formal alpha](label:H13).
10. In cell I13, enter [A chosen Type I error probability for a hypothesis-test decision rule.](enter:I13).
11. In cell H14, enter [Formal beta](label:H14).
12. In cell I14, enter [A Type II error probability for a hypothesis-test decision rule.](enter:I14).

The observed FPR is not automatically &alpha;, and the observed FNR is not automatically &beta;.
They are sample estimates of conditional classification rates. In a formal test, &alpha; and &beta;
refer to long-run error probabilities for a specified decision rule and data-generating model.

#### Step: Test a stricter classifier

For practice, change two `Dog` labels in column B to `Cat`, then recalculate the measures. If a
changed row truly shows your dog, it changes from TP to FN. If it truly shows your cat, it changes
from FP to TN.

**Reflection 1:** You want to find every photo of your dog. Which measure, recall/sensitivity or precision, best describes the feature that matters most? Explain using true positives and false negatives. Write your answer in the Reflection Questions tab.

**Reflection 2:** You use the classifier to choose photos for a short human review. Which measure estimates how often a `Dog` label actually shows your dog? Explain. Write your answer in the Reflection Questions tab.

**Reflection 3:** Describe one way a stricter classifier could improve specificity while making recall/sensitivity worse. What pattern of false positives and false negatives would change? Write your answer in the Reflection Questions tab.

**Reflection 4:** Explain why the false-positive rate from this audit estimates a conditional classification rate but is not automatically the formal Type I error probability, &alpha;. Write your answer in the Reflection Questions tab.
