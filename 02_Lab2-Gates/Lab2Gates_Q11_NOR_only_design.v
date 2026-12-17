module lab2_gates_q11_nor_only (
    input  wire A,
    input  wire B,
    output wire NOT_A,
    output wire A_AND_B,
    output wire A_OR_B
);
    wire na = ~(A | A);
    wire nb = ~(B | B);
    wire nor_ab = ~(A | B);
    assign NOT_A   = na;
    assign A_AND_B = ~(na | nb);
    assign A_OR_B  = ~(nor_ab | nor_ab);
endmodule
