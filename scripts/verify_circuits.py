"""Exhaustive netlist simulator for every Wokwi schematic in this repository."""
import json
from collections import deque
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def simulate_switch_diagram(path: Path, input_names):
    data = json.loads(path.read_text(encoding="utf-8"))
    conns = data["connections"]
    results = {}
    for bits in product([0, 1], repeat=len(input_names)):
        state = dict(zip(input_names, bits))
        adj = {}
        def link(u, v):
            adj.setdefault(u, set()).add(v)
            adj.setdefault(v, set()).add(u)
        for c in conns:
            link(c[0], c[1])
        link("r1:1", "r1:2")
        for name, val in state.items():
            link(f"sw_{name}:2", f"sw_{name}:3" if val else f"sw_{name}:1")
        seen = {"vcc:VCC"}
        q = deque(["vcc:VCC"])
        while q:
            cur = q.popleft()
            for nxt in adj.get(cur, ()):
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
        assert "gnd:GND" not in seen, f"Short circuit detected in {path} for {state}"
        results[bits] = 1 if "led1:A" in seen else 0
    return results


def eval_gate(gtype, a, b=None):
    if gtype == "wokwi-gate-not":
        return 1 - a
    if gtype == "wokwi-gate-and-2":
        return a & b
    if gtype == "wokwi-gate-or-2":
        return a | b
    if gtype == "wokwi-gate-nand-2":
        return 1 - (a & b)
    if gtype == "wokwi-gate-nor-2":
        return 1 - (a | b)
    if gtype == "wokwi-gate-xor-2":
        return a ^ b
    raise ValueError(f"Unsupported gate {gtype}")


def simulate_gate_diagram(path: Path, input_names, output_names, is_tt=False):
    data = json.loads(path.read_text(encoding="utf-8"))
    parts = {p["id"]: p for p in data["parts"]}
    adj = {}
    for c in data["connections"]:
        adj.setdefault(c[0], set()).add(c[1])
        adj.setdefault(c[1], set()).add(c[0])
    if not is_tt:
        for out in output_names:
            adj.setdefault(f"r_{out}:1", set()).add(f"r_{out}:2")
            adj.setdefault(f"r_{out}:2", set()).add(f"r_{out}:1")

    results = {}
    for bits in product([0, 1], repeat=len(input_names)):
        net_val = {}
        for i, name in enumerate(input_names):
            pin = f"chip1:IN{i}" if is_tt else f"sw_{name}:2"
            net_val[pin] = bits[i]

        for _ in range(50):
            changed = True
            while changed:
                changed = False
                for u, val in list(net_val.items()):
                    for v in adj.get(u, ()):
                        if v not in net_val:
                            net_val[v] = val
                            changed = True
                        else:
                            assert net_val[v] == val, f"Driver contention on {v} in {path}"
            for pid, p in parts.items():
                t = p["type"]
                if not t.startswith("wokwi-gate-"):
                    continue
                if t == "wokwi-gate-not":
                    if f"{pid}:IN" in net_val:
                        net_val[f"{pid}:OUT"] = eval_gate(t, net_val[f"{pid}:IN"])
                else:
                    if f"{pid}:A" in net_val and f"{pid}:B" in net_val:
                        net_val[f"{pid}:OUT"] = eval_gate(t, net_val[f"{pid}:A"], net_val[f"{pid}:B"])

        out_tuple = []
        for i, out in enumerate(output_names):
            pin = f"chip2:OUT{i}" if is_tt else f"led_{out}:A"
            assert pin in net_val, f"Unconnected output {pin} in {path}"
            out_tuple.append(net_val[pin])
        results[bits] = tuple(out_tuple)
    return results


def main():
    switch_specs = [
        ("Lab1-Exercise/staircase_diagram.json", ["A", "B"], lambda A, B: A ^ B),
        ("01_Lab2-Exercise/Lab2Ex_Q1_diagram.json", ["A", "B", "C"], lambda A, B, C: (A & B) | C),
        ("01_Lab2-Exercise/Lab2Ex_Q2_diagram.json", ["A", "B", "C", "D"], lambda A, B, C, D: (A | B) & (C | D)),
        ("01_Lab2-Exercise/Lab2Ex_Q3_diagram.json", ["A", "B"], lambda A, B: (1 - A) & B),
        ("01_Lab2-Exercise/Lab2Ex_Q4_diagram.json", ["A", "B", "C"], lambda A, B, C: (A | B) & (1 - C)),
        ("01_Lab2-Exercise/Lab2Ex_Q5_diagram.json", ["A", "B", "C"], lambda A, B, C: A & B & (1 - C)),
    ]
    for rel, ins, fn in switch_specs:
        res = simulate_switch_diagram(ROOT / rel, ins)
        for bits, got in res.items():
            exp = fn(*bits)
            assert got == exp, f"{rel} failed for {bits}: got {got}, expected {exp}"
        print(f"PASS {rel} ({len(res)}/{len(res)} states)")

    gate_specs = [
        ("Lab1-Exercise/staircase", ["A", "B"], ["Y"], lambda A, B: (A ^ B,), True),
        ("02_Lab2-Gates/Lab2Gates_Q1", ["A", "B", "C"], ["Y"], lambda A, B, C: ((A & B) | C,), False),
        ("02_Lab2-Gates/Lab2Gates_Q2", ["A", "B", "C", "D"], ["Y"], lambda A, B, C, D: ((A | B) & (C | D),), False),
        ("02_Lab2-Gates/Lab2Gates_Q3", ["A", "B"], ["Y"], lambda A, B: ((1 - A) & B,), False),
        ("02_Lab2-Gates/Lab2Gates_Q4", ["A", "B", "C"], ["Y"], lambda A, B, C: ((A | B) & (1 - C),), False),
        ("02_Lab2-Gates/Lab2Gates_Q5", ["A", "B", "C"], ["Y"], lambda A, B, C: (A & B & (1 - C),), False),
        ("02_Lab2-Gates/Lab2Gates_Q6_nonzero", ["A", "B", "C"], ["Y"], lambda A, B, C: (1 if (4*A + 2*B + C) in {3, 4, 6, 7} else 0,), False),
        ("02_Lab2-Gates/Lab2Gates_Q6_incl_zero", ["A", "B", "C"], ["Y"], lambda A, B, C: (1 if (4*A + 2*B + C) in {0, 3, 4, 6, 7} else 0,), False),
        ("02_Lab2-Gates/Lab2Gates_Q7_majority", ["A", "B", "C"], ["Y"], lambda A, B, C: (1 if (A + B + C) >= 2 else 0,), False),
        ("02_Lab2-Gates/Lab2Gates_Q8_waveform", ["A", "B", "C"], ["Y"], lambda A, B, C: (1 if (4*A + 2*B + C) in {5, 6} else 0,), False),
        ("02_Lab2-Gates/Lab2Gates_Q9_decoder", ["A", "B", "C"], ["Y0", "Y1", "Y2", "Y3"],
         lambda A, B, C: (A & (1-B) & (1-C), A & (1-B) & C, A & B & (1-C), A & B & C), False),
        ("02_Lab2-Gates/Lab2Gates_Q10_NAND_only", ["A", "B"], ["NOT_A", "A_AND_B", "A_OR_B"],
         lambda A, B: (1 - A, A & B, A | B), False),
        ("02_Lab2-Gates/Lab2Gates_Q11_NOR_only", ["A", "B"], ["NOT_A", "A_AND_B", "A_OR_B"],
         lambda A, B: (1 - A, A & B, A | B), False),
        ("03_Lab3-Advanced-KMap/Lab3_Q1", ["A", "B", "C", "D"], ["Y"],
         lambda A, B, C, D: (1 if (8*A + 4*B + 2*C + D) in {1,2,4,5,6,7,8,9,11,12,13} else 0,), False),
        ("03_Lab3-Advanced-KMap/Lab3_Q2", ["A", "B", "C", "D"], ["Y"],
         lambda A, B, C, D: (1 if (8*A + 4*B + 2*C + D) in {0,1,4,5,10,11,14} else 0,), False),
        ("04_Boolean-Logic-Design-Project/coffee_milk_dispenser", ["CREQ", "MREQ", "M", "T", "C"], ["Coff_Out", "Milk_Out", "Insuff_Qty"],
         lambda CREQ, MREQ, M, T, C: (CREQ & M & (1 - T) & C, MREQ & M & (1 - T), (1 - M) | (1 - C)), False),
    ]

    for prefix, ins, outs, fn, tt_only in gate_specs:
        targets = [(f"{prefix}_diagram_tt.json", True)] if tt_only else [(f"{prefix}_diagram.json", False), (f"{prefix}_diagram_tt.json", True)]
        for rel, is_tt in targets:
            res = simulate_gate_diagram(ROOT / rel, ins, outs, is_tt=is_tt)
            for bits, got in res.items():
                exp = fn(*bits)
                assert got == exp, f"{rel} failed for {bits}: got {got}, expected {exp}"
            print(f"PASS {rel} ({len(res)}/{len(res)} states)")

    print("ALL CIRCUITS VERIFIED SUCCESSFULLY.")


if __name__ == "__main__":
    main()
