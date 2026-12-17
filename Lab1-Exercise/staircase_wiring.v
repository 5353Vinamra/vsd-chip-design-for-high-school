module staircase_wiring (
    input  wire A, // Ground floor switch
    input  wire B, // First floor switch
    output wire Y  // Staircase LED / Bulb
);
    assign Y = A ^ B;
endmodule
