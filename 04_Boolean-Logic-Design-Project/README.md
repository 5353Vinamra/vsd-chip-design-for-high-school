# Boolean Logic Design Project: Coffee / Milk Dispenser Controller

## Signal Definitions
- **Inputs**: `CREQ` (Coffee button), `MREQ` (Milk button), `M` (`1` = milk available), `T` (`1` = cold, `0` = hot), `C` (`1` = coffee powder available)
- **Outputs**: `Coff_Out` (coffee valve), `Milk_Out` (milk valve), `Insuff_Qty` (ingredient missing indicator)

## Boolean Expressions
- **Hot Milk Condition**: $M \cdot \overline{T}$
- **Coffee Valve**: $\text{Coff\_Out} = \text{CREQ} \cdot M \cdot \overline{T} \cdot C$
- **Milk Valve**: $\text{Milk\_Out} = \text{MREQ} \cdot M \cdot \overline{T}$
- **Insufficient Quantity**: $\text{Insuff\_Qty} = \overline{M} + \overline{C}$

## Tiny Tapeout Pin Mapping (`coffee_milk_dispenser_diagram_tt.json`)
- `IN0 = CREQ`, `IN1 = MREQ`, `IN2 = M`, `IN3 = T`, `IN4 = C`
- `OUT0 = Coff_Out`, `OUT1 = Milk_Out`, `OUT2 = Insuff_Qty`
