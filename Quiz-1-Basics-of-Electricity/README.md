# Quiz 1: Basics of Electricity

## Question 1
**Problem:** Find the current in a circuit with a $5\text{ V}$ source connected across a $2\ \Omega$ resistor.

**Solution:**
$$I = \frac{V}{R} = \frac{5\text{ V}}{2\ \Omega} = 2.5\text{ A}$$

---

## Question 2
**Problem:** Find the net voltage across terminal $AB$ for four series cells: $1\text{ V}$, $3\text{ V}$, $3\text{ V}$, and $2\text{ V}$.

**Polarity Trace (from $B$ to $A$):**
- $2\text{ V}$ cell (bottom horizontal): right plate short ($-$), left plate long ($+$) $\Rightarrow +2\text{ V}$
- Lower $3\text{ V}$ cell: bottom plate short ($-$), top plate long ($+$) $\Rightarrow +3\text{ V}$
- Upper $3\text{ V}$ cell: bottom plate long ($+$), top plate short ($-$) $\Rightarrow -3\text{ V}$
- Top $1\text{ V}$ cell: bottom plate short ($-$), top plate long ($+$) $\Rightarrow +1\text{ V}$

**Net Voltage:**
$$V_{AB} = V_A - V_B = (+2) + (+3) + (-3) + (+1) = +3\text{ V}$$
Terminal $A$ is at $+3\text{ V}$ relative to terminal $B$.

---

## Question 3
**Problem:** Find the condition for Bulb A and Bulb B to turn ON (`5V` battery, main switch `S2`, branch 1 has `Bulb A` in series with `S1`, branch 2 has `Bulb B` in series with `S3`).

**Solution:**
- `S2` is in the main feed, so `S2` must be **closed** for any current to flow.
- **Bulb A turns ON** when **`S2` AND `S1` are closed** ($S_2 \cdot S_1 = 1$).
- **Bulb B turns ON** when **`S2` AND `S3` are closed** ($S_2 \cdot S_3 = 1$).

---

## Question 4
**Problem:** What will happen when Switch `S` (connected in parallel across the `BULB` and `5V` source) is operated?

**Solution:**
- **When `S` is open:** Current flows through the `BULB`, so the **bulb is ON**.
- **When `S` is closed:** Switch `S` creates a **direct short circuit** across both the `BULB` and the `5V` battery. Nearly all current bypasses the bulb through `S`, so:
  1. The **bulb turns OFF**.
  2. Excessive short-circuit current flows through the battery and switch `S`, rapidly draining and overheating/damaging the source and wiring in a real circuit.

---

## Question 5
**Problem:** What happens when Switch `S` (in series with the `5V` source) is operated, feeding parallel branches `BULB A` and (`BULB B in series with BULB C`)?

**Solution:**
- **When `S` is open:** No current flows, so **all three bulbs (`A`, `B`, `C`) are OFF**.
- **When `S` is closed:** Current enters both parallel branches, so **all three bulbs turn ON**:
  - `BULB A` gets the full $5\text{ V}$ (brighter).
  - `BULB B` and `BULB C` share $5\text{ V}$ in series ($2.5\text{ V}$ each if identical), glowing dimmer than `BULB A`.
