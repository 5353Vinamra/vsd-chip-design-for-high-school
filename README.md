# Samsung Chip Design for High School Program (VSDIAT)

Complete solutions, Wokwi schematics (`*_diagram.json`), Tiny Tapeout / Verilog-export schematics (`*_diagram_tt.json`), Verilog HDL modules (`*_design.v`), and automated netlist verification for all assignments in **Chip Design for High School**.

## Repository Structure

| Folder | Assignment | Contents |
|---|---|---|
| [`Quiz-1-Basics-of-Electricity`](./Quiz-1-Basics-of-Electricity/README.md) | Quiz 1: Basics of Electricity | Step-by-step solutions for all 5 circuit problems |
| [`Lab1-Exercise`](./Lab1-Exercise/README.md) | Lab 1: Staircase Wiring | 2-way switch Wokwi circuit, Tiny Tapeout schematic, Verilog |
| [`01_Lab2-Exercise`](./01_Lab2-Exercise/README.md) | Lab 2 Exercise: Switch Circuits | Boolean expressions + Wokwi switch/LED circuits for Q1–Q5 |
| [`02_Lab2-Gates`](./02_Lab2-Gates/README.md) | Lab 2 Gates: Logic Gates & Universal Gates | Gate-level Wokwi circuits, Tiny Tapeout schematics, K-maps, and Verilog for Q1–Q11 |
| [`03_Lab3-Advanced-KMap`](./03_Lab3-Advanced-KMap/README.md) | Lab 3: Advanced 4-Variable K-Maps | K-map reductions, Wokwi circuits, Tiny Tapeout schematics, and Verilog for Q1–Q2 |
| [`04_Boolean-Logic-Design-Project`](./04_Boolean-Logic-Design-Project/README.md) | Boolean Logic Design Project | Coffee / Milk Dispenser controller (truth table, equations, Wokwi, Tiny Tapeout, Verilog) |
| [`chipio.txt`](./chipio.txt) | Reference Tiny Tapeout I/O snippet | Original `board-tt-block-input` / `board-tt-block-output` instructions |
| [`scripts/verify_circuits.py`](./scripts/verify_circuits.py) | Automated Netlist Verifier | Exhaustively simulates every Wokwi schematic against its truth table |

## How to Use in Wokwi & Generate Verilog

1. **Interactive LED simulation**: Open [wokwi.com](https://wokwi.com), start a blank project, and paste any `*_diagram.json` into the `diagram.json` tab. Toggle the slide switches (`left = 0`, `right = 1`) and observe the LED(s).
2. **Automatic Verilog generation (`chipio.txt` workflow)**: Paste any `*_diagram_tt.json` (which includes `chip1: board-tt-block-input` and `chip2: board-tt-block-output` from `chipio.txt`) into Wokwi, save the project to get `YOUR_ID`, and visit:
   `https://wokwi.com/api/projects/YOUR_ID/verilog`

## Automated Verification

```bash
python scripts/verify_circuits.py
```
