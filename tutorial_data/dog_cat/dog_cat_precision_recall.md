# Find the dog photos

You search your photo album for dogs. The app finds your Persian cat but misses your pug.
Which one is the false positive? Which one is the false negative?

Now, if you've ever seen a close-up of a pug and a Persian cat, you might give the app a
little credit. Both have big eyes, a round face, and a short muzzle. But you asked for dog
photos. How well did the app do?

Let's check all 100 photos. Each photo shows either your pug or your Persian cat. We made
up the data for this exercise.

You'll need a copy of the student workbook.

**dog_cat_precision_recall.xlsx**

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

| App result | Dog photos | Cat photos | Total |
| --- | --- | --- | --- |
| Selected | | | |
| Skipped | | | |
| Total | | | |

- **Region E1:H4:** calculation

#### At: E6

| Measure | Percent | Denominator |
| --- | --- | --- |
| Precision | | Selected photos |
| Recall (sensitivity) | | Dog photos |
| Specificity | | Cat photos |
| False positive rate (FPR) | | Cat photos |
| False negative rate (FNR) | | Dog photos |
| True positive rate (TPR) | | Dog photos |
| True negative rate (TNR) | | Cat photos |

- **Region E6:G13:** calculation

#### At: E15

| Check your work | Result | Expected |
| --- | --- | --- |
| Dog photos (TPR + FNR) | | 100% |
| Cat photos (TNR + FPR) | | 100% |

- **Region E15:G17:** calculation

### Reflection Questions

1. The app found your Persian cat and missed your pug. Which photo is the false positive, 19 or 25? Which is the false negative? Explain how you know.
2. You want every picture of your pug, even if you have to sort through a few cat pictures. Would you use precision or recall to see how well the app did? Why?
3. What happened to sensitivity and specificity when the app skipped two more photos? Use your new percentages and explain what happened to each pet.
4. Suppose we searched for cats and used "This photo shows a dog" as our null hypothesis. If the app selected a dog photo, would that be a Type I or Type II error? Explain.
5. Six photos of your cat appeared in the search results. A student calculates 6/24 = 25% and calls it the false positive rate. What question did the student actually answer? Which photos belong in the denominator for the false positive rate?

## Tutorial

### Part: How well did the app do?

- **Worksheet:** Dog and cat photos

#### Step: Find the two mistakes

Open your copy of the workbook and click the **Dog and cat photos** tab. Column A gives
the photo number. Column B tells you what the app decided. Column C tells you which pet
is actually in the photo.

We searched for dogs, so the dog is **positive** and the cat is **negative**. The app
selected every photo it labeled `Dog` and skipped every photo it labeled `Cat`.
**True** means the app got it right. **False** means it got it wrong.

Look at photos 19 and 25. Remember, row 1 has the column headings, so photo 19 is in
row 20. Compare B20 with C20, then B26 with C26.

**Reflection 1:** The app found your Persian cat and missed your pug. Which photo is the false positive, 19 or 25? Which is the false negative? Explain how you know. Write your answer in the Reflection Questions tab.

Type each answer in the cell marked **answer here** below its question. Then click **Dog and cat photos** to get back to your calculations.

#### Step: Count the photos

Let's count the dog photos the app found. We need `Dog` in column B **and** `Dog` in
column C of the same row. That's what `COUNTIFS` does. The ranges go through row 201
so you can add photos later. Blank rows won't match either pet.

Fill in the **confusion matrix** in E1:H4. The rows tell you what the app did.
The columns tell you which pet was in the photo. Start with the equals sign and press
Enter after each formula.

1. **True positives** are dog photos the app selected. Use [`=COUNTIFS(B2:B201,"Dog",C2:C201,"Dog")`](enter:F2).
2. **False positives** are cat photos the app selected. Use [`=COUNTIFS(B2:B201,"Dog",C2:C201,"Cat")`](enter:G2).
3. **False negatives** are dog photos the app skipped. Use [`=COUNTIFS(B2:B201,"Cat",C2:C201,"Dog")`](enter:F3).
4. **True negatives** are cat photos the app skipped. Use [`=COUNTIFS(B2:B201,"Cat",C2:C201,"Cat")`](enter:G3).

Now add up each row and column. Use the totals in your formulas so the percentages
will change when you change the search results.

1. How many photos did the app select? Use [`=F2+G2`](enter:H2).
2. How many did it skip? Use [`=F3+G3`](enter:H3).
3. How many dog photos are in the album? Use [`=F2+F3`](enter:F4).
4. How many cat photos are in the album? Use [`=G2+G3`](enter:G4).
5. How many photos did you check altogether? Use [`=H2+H3`](enter:H4).

Show zero decimal places in F2:H4. Did you get 100 in H4? If the 6 and 2 are reversed,
check which column you used for the app's answer in G2 and F3.

| App result | Dog photos | Cat photos | Total |
| --- | --- | --- | --- |
| Selected | 18 true positives | 6 false positives | 24 |
| Skipped | 2 false negatives | 74 true negatives | 76 |
| Total | 20 | 80 | 100 |

#### Step: Why divide by 24 or 20?

Let's ask two questions about the same 18 dog photos. Column G gives you the denominator.

1. **Precision.** Look across the Selected row. Of the 24 photos the app selected, what
   fraction showed your dog? Use [`=F2/H2`](enter:F7).
2. **Recall.** Look down the Dog photos column. Of the 20 dog photos in the album, what
   fraction did the app find? Use [`=F2/F4`](enter:F8).

Select F7:F13. Click the percent button (%) and show one decimal place.

You should get **18/24 = 75% precision** and **18/20 = 90% recall**. In biostatistics,
we also call recall **sensitivity** or the **true positive rate (TPR)**.

**Reflection 2:** You want every picture of your pug, even if you have to sort through a few cat pictures. Would you use precision or recall to see how well the app did? Why? Write your answer in the Reflection Questions tab.

#### Step: What happened to the cats?

The app skipped 74 of the 80 cat photos and selected 6. Both fractions use 80 as the denominator.

1. **Specificity** is the fraction of cat photos the app skipped. Use [`=G3/G4`](enter:F9).
2. **False positive rate (FPR)** is the fraction of cat photos the app selected. Use [`=G2/G4`](enter:F10).
3. **False negative rate (FNR)** is the fraction of dog photos the app skipped. Use [`=F3/F4`](enter:F11).

##### Substep: Check the rates in pairs

You already calculated the other two rates. Link each cell to the answer you have.

1. **True positive rate (TPR)** is another name for sensitivity. Use [`=F8`](enter:F12).
2. **True negative rate (TNR)** is another name for specificity. Use [`=F9`](enter:F13).

Check your work. Each photo was either selected or skipped, so each pair adds up to 100%.

1. Add the two rates for dogs. Use [`=F12+F11`](enter:F16).
2. Add the two rates for cats. Use [`=F13+F10`](enter:F17).

Format F16:F17 as percentages. If either sum differs from 100%, check that both rates
use the same denominator. Compare the individual rates with the table below, too.

| Which photos? | Selected | Skipped |
| --- | --- | --- |
| 20 dog photos | TPR = 18/20 = 90% | FNR = 2/20 = 10% |
| 80 cat photos | FPR = 6/80 = 7.5% | TNR = 74/80 = 92.5% |

#### Step: How does prevalence affect precision?

What fraction of the photos in your album show your dog? That's the **prevalence** of
dog photos. We started with 20 dog photos out of 100, or 20%.

Suppose you take 80 more pictures of your cat. The app selects 6 of the new photos.
Leave your spreadsheet alone for this one. Before you calculate anything, predict what
will happen to precision. Will it go up, go down, or stay the same?

You still have 20 dog photos, but now you have 180 photos in all. Prevalence dropped
to 20/180, or about 11.1%. The app still finds the same 18 dog photos. Now you have
6 more cat photos in the results, so precision drops from **18/24 = 75%** to **18/30 = 60%**.
Sensitivity stays at 18/20 = 90% and specificity stays at 148/160 = 92.5%.

#### Step: Make the app pickier

Back to our original 100 photos. Suppose the app skips two more photos. One is your pug and one is your Persian cat.
Before you change anything, predict what will happen to sensitivity and specificity.

1. In **Dog and cat photos**, change B19 and B20 (photos 18 and 19) from `Dog` to `Cat`. Leave column C alone.
2. Check H4. You still have 100 photos. The app should now select 17 dog photos and 5 cat photos.
3. Compare F8 and F9 with the original sensitivity of 90% and specificity of 92.5%.

**Reflection 3:** What happened to sensitivity and specificity when the app skipped two more photos? Use your new percentages and explain what happened to each pet. Write your answer in the Reflection Questions tab.

Change B19 and B20 back to `Dog`. Check that F2 and G2 are back to 18 and 6 before
you go on.

#### Step: Which error did the app make?

Making the app pickier kept one more cat out of the results, but we lost a dog photo, too.
How do those two kinds of mistakes relate to hypothesis testing? Let's go back to photos 19 and 25.

- Our **null hypothesis**, H<sub>0</sub>, is "This photo shows a cat."
- Our **alternative hypothesis**, H<sub>a</sub>, is "This photo shows a dog."

Think of selecting a photo as rejecting the null hypothesis. Skipping it means we fail
to reject the null hypothesis. Does skipping a photo prove it's a cat? Look at photo 25!

A **Type I error** occurs when we reject a true null hypothesis. The app selected photo
19, a picture of your cat. That's our false positive.

A **Type II error** occurs when we fail to reject a false null hypothesis. The app skipped
photo 25, a picture of your dog. That's our false negative.

In a statistical test, we choose a significance level, &alpha;, before we run the test.
It sets an upper limit on the probability of a Type I error. The probability of a Type II
error, &beta;, depends on the test and the particular alternative we're considering.
Here we counted mistakes in one album. Our 7.5% and 10% describe what happened in that album.

**Reflection 4:** Suppose we searched for cats and used "This photo shows a dog" as our null hypothesis. If the app selected a dog photo, would that be a Type I or Type II error? Explain. Write your answer in the Reflection Questions tab.

#### Step: Which photos did you count?

We're searching for dogs again in the original album. Use this table to check your
formulas. Start with the denominator. Which group of photos did you count?

| Measure | Also called | Formula |
| --- | --- | --- |
| Precision | Positive predictive value (PPV) | TP / (TP + FP) |
| Recall | Sensitivity, true positive rate (TPR) | TP / (TP + FN) |
| Specificity | True negative rate (TNR) | TN / (TN + FP) |
| False positive rate | FPR | FP / (FP + TN) |
| False negative rate | FNR | FN / (FN + TP) |

**Reflection 5:** Six photos of your cat appeared in the search results. A student calculates 6/24 = 25% and calls it the false positive rate. What question did the student actually answer? Which photos belong in the denominator for the false positive rate? Write your answer in the Reflection Questions tab.

Save your copy with your calculations and all five answers.
