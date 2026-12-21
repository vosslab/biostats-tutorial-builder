# The 8:00 AM Brain-Rot Trial

**Measuring effect size with Cohen's d**

Study by the Department of Sleep Deprivation & Questionable Life Choices.

Adapted from a 2026 student group tutorial with its original cartoons.

**brain_rot.xlsx**

![The students have a plan to ban 8:00 AM classes. Now they need evidence.](assets/ban_strategy.webp)

## Workbook

### Sheet: Student Template

- **Region A1:C101:** source
- **Region E1:G4:** calculation
- **Region E6:F9:** calculation

| Participant ID | Early Birds (8 AM score) | Night Owls (8 AM score) |
| --- | ---: | ---: |
| Subject 1 | 88 | 74 |
| Subject 2 | 92 | 68 |
| Subject 3 | 85 | 79 |
| Subject 4 | 90 | 72 |
| Subject 5 | 81 | 81 |
| Subject 6 | 95 | 65 |
| Subject 7 | 87 | 75 |
| Subject 8 | 89 | 70 |
| Subject 9 | 84 | 77 |
| Subject 10 | 91 | 69 |
| Subject 11 | 86 | 73 |
| Subject 12 | 94 | 71 |

#### At: E1

| Statistic | Early Birds | Night Owls |
| --- | --- | --- |
| Sample size (n) | | |
| Mean score | | |
| Sample standard deviation | | |

#### At: E6

| Calculation | Value |
| --- | --- |
| Raw mean difference (Early Birds minus Night Owls) | |
| Pooled standard deviation | |
| Cohen's d | |

### Reflection Questions

1. Which group appears to have struggled to remember how to spell their own name at 8:00 AM? What do you see in the scores? Estimate the gap between group averages in test points.
2. On average, how many test points separated the Early Birds and Night Owls in this sample? Which group scored higher on average?
3. Complete the sentence using your result. "On average, Early Birds scored ___ pooled standard deviations higher than Night Owls on the 8:00 AM Cognitive Survival Exam." How would you classify the size of this gap using the rough benchmarks?
4. What evidence would you need to predict what would happen to Night Owls' scores if the exam moved to a later time?
5. Write a two-sentence recommendation to the University Academic Senate. Use the raw mean difference and Cohen's d, and give one limitation of the evidence.

## Tutorial

### Part: Comparing Early Birds and Night Owls

- **Worksheet:** Student Template

It is a universally acknowledged truth that 8AM exams are a human rights violation.
However, the academic board insists on empirical evidence before moving the exam to
11:30 AM. In this exercise, you'll compare two groups' scores on the 8:00 AM Cognitive
Survival Exam. It measures memory, reaction time, and basic human functioning before
noon, scored out of 100.

- **Early Birds** VOLUNTARILY wake up at 5:00 AM, drink green juice, and journal about life.
- **Night Owls** peak at 2:00 AM, treat iced coffee as a core food group, and experience
  physical pain when exposed to direct sunlight before noon.

![Green juice at sunrise for the Early Bird, iced coffee at 2:00 AM for the Night Owl.](assets/early_bird_night_owl.webp)

Ladies and gentlemen, we will be using Cohen's d. A p-value can help you assess evidence
against a null hypothesis. Cohen's d answers a different question. How far apart are the
average exam scores compared with the variation within the groups?

#### Step: The data dump and sanity check

1. Open **brain_rot.xlsx** in Google Sheets. Choose **File > Make a copy** and work in your copy.
2. Click **Student Template**. Column B holds the Early Birds' 8:00 AM exam scores, and
   column C holds the Night Owls' scores. Each column is a separate group. Scores that
   share a row belong to different people.
3. Eyeball the scores in both columns before you run any formulas.

![The Early Bird has a question for the class. The Night Owl has one of his own. Is there a Q in Jeff?](assets/jeff_checkpoint.webp)

**Reflection 1:** Which group appears to have struggled to remember how to spell their own name at 8:00 AM? What do you see in the scores? Estimate the gap between group averages in test points. Write your answer in the Reflection Questions tab.

Type each answer in the cell marked **answer here** below its question. Click **Student Template**
to return to your calculations.

#### Step: Summarize each group's scores

The sample size tells you how many scores you have. The mean is the average. The sample
standard deviation measures how spread out the scores are around their own group mean.
Both score ranges run through row 101 so you can add observations. The formulas ignore
blank cells, and columns E through G keep the calculations beside the data.

1. In cell F2, count the Early Birds' scores.
   [`=COUNT(B2:B101)`](enter:F2)
2. In cell G2, count the Night Owls' scores.
   [`=COUNT(C2:C101)`](enter:G2)
3. In cell F3, find the Early Birds' mean score.
   [`=AVERAGE(B2:B101)`](enter:F3)
4. In cell G3, find the Night Owls' mean score.
   [`=AVERAGE(C2:C101)`](enter:G3)
5. In cell F4, find the Early Birds' sample standard deviation.
   [`=STDEV.S(B2:B101)`](enter:F4)
6. In cell G4, find the Night Owls' sample standard deviation.
   [`=STDEV.S(C2:C101)`](enter:G4)

Check that you have 12 scores in each group. The means should be about 88.500 and 72.833
points, and the sample standard deviations about 4.167 and 4.668 points, respectively.

#### Step: Find the raw mean difference

![The Early Bird has put the difference between the two means on the board. What number belongs in place of the question mark?](assets/stats_homework.webp)

1. In cell F7, subtract the Night Owls' mean from the Early Birds' mean.
   [`=F3-G3`](enter:F7)

The gap should be about 15.667 test points. A positive difference means the Early Birds'
mean was higher. A negative difference would mean the Night Owls' mean was higher.
Compare the calculated gap with your estimate from the warm-up.

**Reflection 2:** On average, how many test points separated the Early Birds and Night Owls in this sample? Which group scored higher on average? Write your answer in the Reflection Questions tab.

#### Step: Unleash Cohen's d

Imagine two scenarios where Early Birds beat Night Owls by an average of 15 points.

- **Scenario A.** Both groups are hyper-consistent. Each group has a standard deviation
  of about 3 points. The 15-point gap is about five times that spread.
- **Scenario B.** Individual scores are wildly unpredictable. Each group has a standard
  deviation of about 30 points. Now the same 15-point gap is only half that spread.

How do we find one measure of spread when the two groups have different standard deviations?

![At the Cohen's d calculator, the Night Owl wonders whether dividing by the pooled spread means dividing the brain rot by a pool.](assets/cohens_d_calculator.webp)

##### Substep: Pool the spread within groups

Use the two sample standard deviations in F4 and G4. Square each one to get its group's
variance, then take a weighted average of the two variances. Each weight is the group
size minus one because we estimated a mean for each group. Here the two groups are the
same size, so their variances count equally. Using the weights lets your worksheet handle
unequal group sizes, too. Take the square root to get back to units of test points.

1. In cell F8, calculate the pooled standard deviation.
   [`=SQRT(((F2-1)*F4^2+(G2-1)*G4^2)/(F2+G2-2))`](enter:F8)

Check for about 4.424 points in F8. The pooled standard deviation gives you one yardstick
for the 15.667-point gap.

##### Substep: Divide the difference by the spread

1. In cell F9, divide the raw difference by the pooled standard deviation.
   [`=F7/F8`](enter:F9)

You should get about +3.541. The test-point units cancel. The sign comes from the order
of subtraction, and the magnitude tells you the size of the gap in pooled standard
deviations. If you reversed the groups, the result would be about &minus;3.541.

A rough benchmark guide for the magnitude of d calls 0.20 small, 0.50 medium, and 0.80
large. Use the magnitude even when d is negative. Whether a gap matters in practice
depends on what the scores measure and how people will use them.

**Reflection 3:** Complete the sentence using your result. "On average, Early Birds scored ___ pooled standard deviations higher than Night Owls on the 8:00 AM Cognitive Survival Exam." How would you classify the size of this gap using the rough benchmarks? Write your answer in the Reflection Questions tab.

#### Step: Final boss challenge

![In the Night Owl's dream, the Senate bans 8:00 AM classes. The owl takes flight through the confetti.](assets/senate_celebration.webp)

Both groups took the exam at 8:00 AM. The gap describes how these groups scored at
that time, and we have no exam scores from 11:30 AM. Before you declare victory, consider
whether the groups could also differ in prior preparation or in how students were selected.

**Reflection 4:** What evidence would you need to predict what would happen to Night Owls' scores if the exam moved to a later time? Write your answer in the Reflection Questions tab.

The University Academic Senate wants to hear from the Department of Sleep Deprivation
& Questionable Life Choices. Explain what you found and what you would do next.

**Reflection 5:** Write a two-sentence recommendation to the University Academic Senate. Use the raw mean difference and Cohen's d, and give one limitation of the evidence. Write your answer in the Reflection Questions tab.

Save your copy with your calculations and all five answers.
