# Task 01 - Specify Logic: explanation script

This project specifies a simple combinational digital controller using the supplied synthetic practice data.

There are four inputs: reset, enable, input A and input B, and one output Y. The Boolean expression is NOT reset AND enable AND input A AND input B. The output is HIGH only in case T08, when reset is LOW and all other inputs are HIGH.

Reset is active HIGH and has priority over all other signals. Since the data specifies no state or clock, I have assumed a combinational design.

The input dataset contains all 16 binary combinations. The local Python reference model was executed and matched all 16 supplied expected outputs. The five targeted checks, covering normal input, missing input, invalid input, reset and disable, also passed. Missing or invalid CSV input is rejected rather than silently replaced.

The submission contains the original synthetic data, truth table, reproducible validator, actual test log, Verilog module and testbench, and project report. Verilog simulation is optional and has not been executed in this package.

Thank you.
