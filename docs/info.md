## How it works

The combinational full adder adds A, B, and carry-in to produce a sum and carry-out. The sum is the XOR of the three inputs. Carry-out is high when at least two inputs are high.

## How to test

Drive A, B, and carry-in on inputs 0, 1, and 2. Apply all eight input combinations. Read sum on output 0 and carry-out on output 1. Together, these bits should equal A + B + carry-in. The design has no clock requirement.

## External hardware

None.
