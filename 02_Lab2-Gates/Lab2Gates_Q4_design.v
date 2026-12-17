module lab2_gates_q4 (input wire A, input wire B, input wire C, output wire Y);
    assign Y = (A | B) & (~C);
endmodule
