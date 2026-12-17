module coffee_milk_dispenser (
    input  wire CREQ,
    input  wire MREQ,
    input  wire M,
    input  wire T,
    input  wire C,
    output wire Coff_Out,
    output wire Milk_Out,
    output wire Insuff_Qty
);
    assign Coff_Out   = CREQ & M & (~T) & C;
    assign Milk_Out   = MREQ & M & (~T);
    assign Insuff_Qty = (~M) | (~C);
endmodule
