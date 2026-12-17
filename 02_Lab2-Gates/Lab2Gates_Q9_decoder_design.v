module lab2_gates_q9_decoder (
    input  wire A,
    input  wire B,
    input  wire C,
    output wire Y0,
    output wire Y1,
    output wire Y2,
    output wire Y3
);
    assign Y0 = A & ~B & ~C;
    assign Y1 = A & ~B &  C;
    assign Y2 = A &  B & ~C;
    assign Y3 = A &  B &  C;
endmodule
