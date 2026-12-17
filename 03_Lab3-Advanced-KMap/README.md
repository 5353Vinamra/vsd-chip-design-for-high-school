# Lab 3: Advanced 4-Variable K-Map Simplifications

## Problem 1 (`Lab3_Q1_*`)
$Y = \sum m(1, 2, 4, 5, 6, 7, 8, 9, 11, 12, 13)$ with `A` (MSB) and `D` (LSB).

```
        CD
AB     00  01  11  10
00 |    0   1   0   1
01 |    1   1   1   1
11 |    1   1   0   0
10 |    1   1   1   0
```

**Minimal SOP:**
$$Y = \overline{C} D + \overline{A} C \overline{D} + \overline{A} B + A \overline{C} + A \overline{B} D$$

---

## Problem 2 (`Lab3_Q2_*`)
$Y = \sum m(0, 1, 4, 5, 10, 11, 14)$ with `A` (MSB) and `D` (LSB).

```
        CD
AB     00  01  11  10
00 |    1   1   0   0
01 |    1   1   0   0
11 |    0   0   0   1
10 |    0   0   1   1
```

**Minimal SOP:**
$$Y = \overline{A}\,\overline{C} + A \overline{B} C + A C \overline{D}$$
