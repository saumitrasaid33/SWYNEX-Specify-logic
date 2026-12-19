# Task 01 - Specify Logic
VLSI Design Internship | SWYNEX Technologies | Curriculum V2

## Objective
Specify the Boolean function, exhaustive truth table, clock/reset assumptions and reproducible validation for a simulated digital controller using the supplied fictional practice dataset.

## Logic specification
`Y = (~reset) & enable & input_a & input_b`

| Signal | Direction | Assumption |
|---|---|---|
| reset | Input | Active HIGH; forces Y=0 regardless of other inputs |
| enable | Input | Active HIGH; Y=0 when disabled |
| input_a / input_b | Input | Binary data, 0 or 1 |
| y | Output | Combinational binary output |
| clock | Not used | No sequential behavior is specified by the data |

The controller is intentionally combinational: the source table has no clock, state, or timing column. Reset acts as a dominant combinational override, not a clocked register reset. No physical propagation delay, gate-level netlist or timing constraints are specified.

The four inputs yield 16 combinations. Only source case T08 (0,1,1,1) returns 1. The CSV validator rejects missing or non-binary inputs before evaluating the function; this is file-level input validation, not an RTL error output.

## Files and workflow
1. `input/practice-data.csv` and `input/data-dictionary.csv`: preserved original synthetic files.
2. `design/controller.v`: optional Verilog RTL implementation of the specification.
3. `design/tb_controller.v`: exhaustive 16-case RTL testbench.
4. `validation/validation-template.csv`: preserved original template.
5. `validation/synthetic-tests.csv`: added synthetic missing-input and non-binary-input cases; blank expected_output is intentional for rejected inputs.
6. `validation/validate.py`: reproducible reference-model implementation and checks.
7. `results/truth-table.csv`: separate output containing all original columns plus observed_output and pass_fail.
8. `results/validation-results.csv`: completed template with three required checks and two extra checks.
9. `results/test-log.txt`: actual local Python execution evidence.
10. `results/functional-output.png`: visual summary of the actual Python results.
11. `docs/Task_01_Report.pdf`: short project report.
12. `docs/explanation-script.md`: optional presentation script.

## Reproduce
From the project root, run:

```sh
python3 validation/validate.py
```

On Windows, use `python validation/validate.py` (Python 3 installed). No third-party Python packages are needed to reproduce the CSV results and logs.

The generated log reports 16/16 correct binary combinations and 5/5 targeted checks passing. It will return a nonzero exit status if a mismatch occurs.

### Optional Verilog simulation
The RTL and testbench are included for further hardware-design practice. They were not executed in an HDL simulator in the local environment. In Vivado, add controller.v as a design source, tb_controller.v as a simulation source, set tb_controller as simulation top, and run behavioral simulation. Alternatively, with Icarus Verilog installed:

```sh
iverilog -g2012 -s tb_controller -o controller_sim design/controller.v design/tb_controller.v
vvp controller_sim
```

The expected result is 16/16 binary input cases passing; this is not a claimed observed RTL result. Missing inputs and out-of-range CSV values are tested by the Python validator rather than driving them into single-bit HDL ports.

## Limitations and hygiene
- Inputs are synthetic; no real client or production data is used.
- This package establishes the specification and software-level functional evidence only; no Vivado synthesis, HDL simulation, physical implementation, timing signoff or hardware verification is claimed.
- The original practice CSV, dictionary and template remain unchanged. The two additional test records are separately identified as synthetic.
- No passwords, API keys, personal records or confidential files are included.

Source material: SWYNEX VLSI Design Internship Task 01 task brief, learning guide and submission checklist; supplied practice CSV, dictionary and template.
