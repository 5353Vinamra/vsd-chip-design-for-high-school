# Lab 2 Exercise: Switch Circuits & Logical Expressions

Switch convention used in all Wokwi schematics (`wokwi-slide-switch`):
- `0` (Left): connects `pin 2` (common) to `pin 1` (`NC`, Normally Closed)
- `1` (Right): connects `pin 2` (common) to `pin 3` (`NO`, Normally Open)

## Summary of Circuits

| Question | Circuit Topology | Logical Expression | Wokwi Circuit |
|---|---|---|---|
| **1** | `(A in series with B)` in parallel with `C` | $Y = (A \cdot B) + C$ | [`Lab2Ex_Q1_diagram.json`](./Lab2Ex_Q1_diagram.json) |
| **2** | `(A \|\| B)` in series with `(C \|\| D)` | $Y = (A + B) \cdot (C + D)$ | [`Lab2Ex_Q2_diagram.json`](./Lab2Ex_Q2_diagram.json) |
| **3** | SPDT `A` (`NC` wired) in series with `B` | $Y = \overline{A} \cdot B$ | [`Lab2Ex_Q3_diagram.json`](./Lab2Ex_Q3_diagram.json) |
| **4** | `(A \|\| B)` in series with SPDT `C` (`NC` wired) | $Y = (A + B) \cdot \overline{C}$ | [`Lab2Ex_Q4_diagram.json`](./Lab2Ex_Q4_diagram.json) |
| **5** | `A` in series with `B` in series with SPDT `C` (`NC` wired) | $Y = A \cdot B \cdot \overline{C}$ | [`Lab2Ex_Q5_diagram.json`](./Lab2Ex_Q5_diagram.json) |
