// Task 01 - Specify Logic: combinational controller.
module controller (
    input  wire reset,
    input  wire enable,
    input  wire input_a,
    input  wire input_b,
    output wire y
);
    assign y = (~reset) & enable & input_a & input_b;
endmodule
