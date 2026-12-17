module lab2_gates_q10_nand_only (
    input  wire A,
    input  wire B,
    output wire NOT_A,
    output wire A_AND_B,
    output wire A_OR_B
);
    wire na = ~(A & A);
    wire nb = ~(B & B);
    wire nab = ~(A & B);
    assign NOT_A   = na;
    assign A_AND_B = ~(nab & nab);
    assign A_OR_B  = ~(na & nb);
endmodule
