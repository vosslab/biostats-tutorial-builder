# The Great Bacteria Battle: The Case of the Misleading Graphs

Adapted from a tutorial by a 2026 student group.

You'll need the student workbook to make and compare two charts.

**bacteria_battle.xlsx**

![Two microbe detectives stand on a Petri dish, ready to investigate Dr. Culture's graph.](assets/microbe_detectives.webp)

## Workbook

### Sheet: Colony counts

- **Region A1:B3:** source
- **Region D1:E3:** results

| Scientist and temperature | Number of colonies |
| --- | --- |
| Dr. Germ (25 &deg;C) | 95 |
| Dr. Culture (37 &deg;C) | 105 |

#### At: D1

| Result | Value |
| --- | --- |
| Difference in colonies | |
| Percentage increase (%) | |

### Reflection Questions

1. Based on your graph, which temperature produced more bacterial colonies? Does the difference appear large or small?
2. What happened when you changed the y-axis from 0 to 80? Did the difference between the two temperatures appear larger?
3. Which graph is more misleading? Explain why changing the y-axis can influence how someone interprets the results.
4. Does the actual percentage increase support the dramatic difference shown in Dr. Culture's graph? Explain your answer.
5. In two to three sentences, explain why scientists should carefully choose graph scales and how misleading graphs could affect scientific research.

## Tutorial

### Part: The graph investigation

- **Worksheet:** Colony counts

Welcome to Microbe University, where the annual Bacteria Growth Battle is about to begin!
Two competitive scientists, Dr. Germ and Dr. Culture, are determined to prove that their
experimental temperature produces the most bacterial growth.

Dr. Germ grows bacteria at 25 &deg;C, while Dr. Culture grows bacteria at 37 &deg;C. After
24 hours, they count their bacterial colonies. Dr. Germ records 95 colonies, while
Dr. Culture records 105 colonies.

Dr. Culture is excited to win, but she wants her results to look even more impressive.
When she presents her graph, the judges are amazed! Dr. Germ takes a closer look and
notices something suspicious.

> "Hold on! Why does your graph make it look like you grew twice as many bacteria?"

Now it's your turn to become a statistics detective. You can compare the two colony
counts, but each scientist worked at a different temperature. Even if both scientists
repeated the experiment at their own temperature, any differences in how they worked
would still be confounded with temperature. To test the effect of temperature, have
both scientists repeat the experiment at both temperatures and keep the other growing
conditions the same.

#### Step: Make the first graph

1. Open **bacteria_battle.xlsx** in Google Sheets. Choose **File > Make a copy** and work in your copy.
2. Click the **Colony counts** tab. The two scientists' colony counts are already in A1:B3.
3. Select **A1:B3** and choose **Insert > Chart**. In **Setup**, choose **Column chart**.
4. Under **Customize > Vertical axis**, set the minimum to **0** and the maximum to **120**.
5. Under **Customize > Chart & axis titles**, title the graph **Bacterial Growth at
   Different Temperatures**. Label the horizontal axis **Scientist and temperature**
   and the vertical axis **Number of colonies**.

**Reflection 1:** Based on your graph, which temperature produced more bacterial colonies? Does the difference appear large or small? Write your answer in the Reflection Questions tab.

Type each answer in the cell marked **answer here** below its question. Click **Colony counts**
to return to your charts and calculations.

#### Step: Change the y-axis scale

Dr. Culture has a trick up her sleeve! She starts her graph at 80 instead of zero.
Before trying it, predict what will happen to the apparent difference between the bars.

1. Click your first chart and choose **Copy chart** from its three-dot menu. Click a
   blank cell on the **Colony counts** tab and paste (Ctrl+V or Command+V on a Mac).
2. Double-click the copied chart. Under **Customize > Vertical axis**, change the
   minimum from **0** to **80**. Keep the maximum at **120** and the same colony counts.
3. Drag the copy beside the original. Keep both charts the same size so you can
   compare their scales.

**Reflection 2:** What happened when you changed the y-axis from 0 to 80? Did the difference between the two temperatures appear larger? Write your answer in the Reflection Questions tab.

#### Step: Compare the graphs

Look at where the bars start and end in each chart. On the zero-based chart, the
bars represent 95 and 105 colonies. When the axis starts at 80, only 15 and 25
colonies' worth of each bar is visible. Those visible segments make Dr. Culture's bar
look about 1.67 times as tall. Check the tick marks to see where each bar actually ends.

**Reflection 3:** Which graph is more misleading? Explain why changing the y-axis can influence how someone interprets the results. Write your answer in the Reflection Questions tab.

#### Step: Calculate the actual difference

The judges asked you to check Dr. Culture's results before choosing the winner. Predict
how much higher her count was as a percentage of Dr. Germ's count. Then check the numbers.

1. To find the difference in colony counts, enter this formula in **E2**.
   [`=B3-B2`](enter:E2)
2. To find the percentage increase relative to Dr. Germ's count, enter this formula in **E3**.
   [`=(B3-B2)/B2*100`](enter:E3)

The second formula already converts the result to a percentage.

Dr. Culture counted **10 more colonies** than Dr. Germ, an increase of about **10.5%**.
The two bar tops are 10 colonies apart in both charts. The cut-off at 80 changes the
visible bar lengths and exaggerates how large the gap looks relative to Dr. Germ's count.

**Reflection 4:** Does the actual percentage increase support the dramatic difference shown in Dr. Culture's graph? Explain your answer. Write your answer in the Reflection Questions tab.

#### Step: Report back to the judges

Congratulations, Detective! You've uncovered the mystery behind Dr. Culture's
misleading graph. Tell the judges which graph you'd show and what the colony counts
support. Use the axes and the actual counts as evidence.

**Reflection 5:** In two to three sentences, explain why scientists should carefully choose graph scales and how misleading graphs could affect scientific research. Write your answer in the Reflection Questions tab.

**Case closed!** Save your copy with both charts, your calculations, and all five answers.
