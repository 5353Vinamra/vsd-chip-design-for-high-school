# Lab 2 Gates: Combinational Logic & Universal Gates

Each problem includes an interactive Wokwi schematic (`*_diagram.json`), a Tiny Tapeout schematic (`*_diagram_tt.json`), and Verilog (`*_design.v`).

## Q1–Q5: Gate-Level Implementations of Lab 2 Exercise
1. **Q1**: $Y = (A \cdot B) + C$ — `Lab2Gates_Q1_*`
2. **Q2**: $Y = (A + B) \cdot (C + D)$ — `Lab2Gates_Q2_*`
3. **Q3**: $Y = \overline{A} \cdot B$ — `Lab2Gates_Q3_*`
4. **Q4**: $Y = (A + B) \cdot \overline{C}$ — `Lab2Gates_Q4_*`
5. **Q5**: $Y = A \cdot B \cdot \overline{C}$ — `Lab2Gates_Q5_*`

## Q6: 3-Bit Number `ABC` Multiple of 3, 4, or 7
- **Non-zero multiples (`3, 4, 6, 7`)**: $\sum m(3, 4, 6, 7) \Rightarrow Y = B C + A \overline{C}$ (`Lab2Gates_Q6_nonzero_*`)
- **Including zero (`0, 3, 4, 6, 7`)**: $\sum m(0, 3, 4, 6, 7) \Rightarrow Y = \overline{B}\,\overline{C} + B C + A B$ (`Lab2Gates_Q6_incl_zero_*`)

## Q7: 3-Input Majority Logic
Minterms: $\sum m(3, 5, 6, 7)$
```
      BC
A   00  01  11  10
0 |  0   0   1   0
1 |  0   1   1   1
```
**Minimal SOP**: $Y = A B + B C + A C$ (`Lab2Gates_Q7_majority_*`)

## Q8: Timing Waveform Logic
From the waveform across `000`–`111`, `Y = 1` at `101 (m5)` and `110 (m6)`:
$$Y = A \overline{B} C + A B \overline{C} = A (B \oplus C)$$
(`Lab2Gates_Q8_waveform_*`)

## Q9: 2-to-4 Decoder with Enable `A`
- $Y_0 = A \overline{B} \overline{C}$, $Y_1 = A \overline{B} C$, $Y_2 = A B \overline{C}$, $Y_3 = A B C$ (`Lab2Gates_Q9_decoder_*`)

## Q10: Universal 2-Input NAND Gate Realizations (`Lab2Gates_Q10_NAND_only_*`)
- `NOT(A) = NAND(A, A)`
- `A . B  = NAND(NAND(A, B), NAND(A, B))`
- `A + B  = NAND(NAND(A, A), NAND(B, B))`

## Q11: Universal 2-Input NOR Gate Realizations (`Lab2Gates_Q11_NOR_only_*`)
- `NOT(A) = NOR(A, A)`
- `A . B  = NOR(NOR(A, A), NOR(B, B))`
- `A + B  = NOR(NOR(A, B), NOR(A, B))`
