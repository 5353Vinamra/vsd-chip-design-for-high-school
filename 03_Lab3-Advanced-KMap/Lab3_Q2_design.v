module lab3_q2 (input wire A, input wire B, input wire C, input wire D, output wire Y);
    assign Y = (~A & ~C) | (A & ~B & C) | (A & C & ~D);
endmodule
