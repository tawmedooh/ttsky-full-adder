## How it works

The 1-bit full adder adds inputs A and B and a carry-in bit (Cin). Sum is the low bit of the result. Carry-out (Cout) is high when at least two inputs are high. The circuit is combinational.

- Sum = A XOR B XOR Cin
- Cout = (A AND B) OR ((A OR B) AND Cin)

| A | B | Cin | Sum | Cout |
|---|---|-----|-----|------|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

## How to test

Apply the eight input combinations to ui[0] (A), ui[1] (B), and ui[2] (Cin). Read Sum on uo[0] and Cout on uo[1]. The cocotb test checks the two-bit result against A + B + Cin and verifies that unused output bits remain zero.

## External hardware

None. The project was verified through simulation and physical prechecks.
