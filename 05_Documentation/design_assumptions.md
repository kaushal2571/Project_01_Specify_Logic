
# Design Assumptions

## 1. Logic Function

The output is HIGH only when all the following
conditions are satisfied:

- reset = 0
- enable = 1
- input_a = 1
- input_b = 1

Boolean expression:

Y = NOT(reset) AND enable AND input_a AND input_b

## 2. Input Assumptions

- All inputs are binary.
- Valid input values are 0 and 1.
- Missing inputs are rejected.
- Values outside 0 and 1 are rejected.

## 3. Reset Assumptions

- Reset is active HIGH.
- When reset = 1, output = 0.
- When reset = 0, normal logic operation is allowed.
- Reset timing behaviour is not specified in the supplied data.

## 4. Clock Assumptions

- No clock input is provided in the supplied dataset.
- Clock frequency is not specified.
- Synchronous or asynchronous operation is not established.
- The current implementation models combinational logic.

## 5. Limitations

- This is a logic specification exercise.
- No physical hardware implementation is included.
- No timing or propagation-delay analysis is performed.
