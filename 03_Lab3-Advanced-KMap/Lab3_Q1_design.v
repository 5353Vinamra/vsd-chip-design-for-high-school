module lab3_q1 (input wire A, input wire B, input wire C, input wire D, output wire Y);
    assign Y = (~C & D) | (~A & C & ~D) | (~A & B) | (A & ~C) | (A & ~B & D);
endmodule
