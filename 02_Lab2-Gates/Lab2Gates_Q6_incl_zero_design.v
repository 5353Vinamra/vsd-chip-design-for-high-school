module lab2_gates_q6_incl_zero (input wire A, input wire B, input wire C, output wire Y);
    assign Y = (~B & ~C) | (B & C) | (A & B);
endmodule
