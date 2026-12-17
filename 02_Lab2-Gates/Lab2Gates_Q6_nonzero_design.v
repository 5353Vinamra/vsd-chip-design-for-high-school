module lab2_gates_q6_nonzero (input wire A, input wire B, input wire C, output wire Y);
    assign Y = (B & C) | (A & ~C);
endmodule
