`timescale 1ns/1ps

module tb_controller;
    reg reset, enable, input_a, input_b;
    wire y;
    reg expected;
    integer i, failures;

    controller dut (
        .reset(reset), .enable(enable),
        .input_a(input_a), .input_b(input_b), .y(y)
    );

    initial begin
        failures = 0;
        // Exhaustive binary input combinations, in supplied CSV order.
        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = i[3:0];
            expected = (i == 7); // Only supplied case T08 is HIGH.
            #10;
            if (y !== expected) begin
                failures = failures + 1;
                $display("FAIL T%02d: exp=%b observed=%b", i+1, expected, y);
            end else begin
                $display("PASS T%02d: exp=%b observed=%b", i+1, expected, y);
            end
        end
        $display("Summary: %0d/16 passed", 16-failures);
        if (failures != 0) $stop;
        $finish;
    end
endmodule
