# Lab 1 Exercise: Staircase Wiring

## Problem Statement
Control a single light (LED) from two locations (ground floor switch `A` and first floor switch `B`) so flipping either switch toggles the light ON or OFF.

## Logic & Truth Table (XOR Two-Way Wiring)
Using two SPDT slide switches (`wokwi-slide-switch`) wired with crossed traveler lines (`sw_A:1 -> sw_B:3` and `sw_A:3 -> sw_B:1`):

| Ground Floor (`A`) | First Floor (`B`) | LED (`Y = A XOR B`) |
|---|---|---|
| 0 (Left) | 0 (Left) | 0 (OFF) |
| 0 (Left) | 1 (Right) | 1 (ON) |
| 1 (Right) | 0 (Left) | 1 (ON) |
| 1 (Right) | 1 (Right) | 0 (OFF) |

## Files
- [`staircase_diagram.json`](./staircase_diagram.json): Two `wokwi-slide-switch` SPDT switches + `220 Ω` resistor + LED.
- [`staircase_diagram_tt.json`](./staircase_diagram_tt.json): Tiny Tapeout `board-tt-block-input` / `board-tt-block-output` version using `wokwi-gate-xor-2`.
- [`staircase_wiring.v`](./staircase_wiring.v): Verilog HDL module.
