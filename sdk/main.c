#include "xgpio.h"
#include "xil_printf.h"
#include "xparameters.h"
#include "string.h"

XGpio gpio;

int main() {
    XGpio_Initialize(&gpio, XPAR_AXI_GPIO_0_DEVICE_ID);
    XGpio_SetDataDirection(&gpio, 1, 0xFF);

    xil_printf("Logic Analyzer Ready\r\n");

    u8 prev_sw = 0xFF;
    int timeout = 0;

    while(1) {
        u8 sw = (u8) XGpio_DiscreteRead(&gpio, 1);

        u8 sw0 = (sw >> 0) & 1;  // Input A
        u8 sw1 = (sw >> 1) & 1;  // Input B
        u8 sw2 = (sw >> 2) & 1;  // Gate select bit 0
        u8 sw3 = (sw >> 3) & 1;  // Gate select bit 1
        u8 sw4 = (sw >> 4) & 1;  // Gate select bit 2

        u8 gate_sel = (sw4 << 2) | (sw3 << 1) | sw2;

        u8 out   = 0;
        u8 sum   = 0;
        u8 carry = 0;
        u8 is_adder = 0;
        char* gate_name;

        switch(gate_sel) {
            case 0:
                out = sw0 & sw1;
                gate_name = "AND";
                break;
            case 1:
                out = sw0 | sw1;
                gate_name = "OR";
                break;
            case 2:
                out = !(sw0 & sw1);
                gate_name = "NAND";
                break;
            case 3:
                out = !(sw0 | sw1);
                gate_name = "NOR";
                break;
            case 4:
                out = sw0 ^ sw1;
                gate_name = "XOR";
                break;
            case 5:
                out = !(sw0 ^ sw1);
                gate_name = "XNOR";
                break;
            case 6:
                // Half Adder
                sum   = sw0 ^ sw1;
                carry = sw0 & sw1;
                is_adder = 1;
                gate_name = "HADD";
                break;
            default:
                out = !(sw0 & sw1);
                gate_name = "NAND";
                break;
        }

        if(sw != prev_sw || timeout >= 15) {

            if(is_adder == 1) {
                // Half adder sends SUM and CARRY separately
                xil_printf("%d,%d,%d,%d,%s\r\n",
                    sw0, sw1, sum, carry, gate_name);
            } else {
                // Normal gate sends single output
                // send carry as 0 to keep format same
                xil_printf("%d,%d,%d,%d,%s\r\n",
                    sw0, sw1, out, 0, gate_name);
            }

            prev_sw = sw;
            timeout = 0;
        }

        timeout++;
        for(volatile int i = 0; i < 2000000; i++);
    }
    return 0;
}
