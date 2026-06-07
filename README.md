# FPGA Logic Analyzer

A real-time logic analyzer built on the Boolean Board (Xilinx Spartan-7 FPGA)

## Features
- Real-time waveform display using Python matplotlib
- Supports 7 operations: AND, OR, NAND, NOR, XOR, XNOR, Half Adder
- Live gate switching using onboard switches
- MicroBlaze soft processor for computation
- UART communication to PC at 9600 baud

## Hardware
- Board: Boolean Board by RealDigital
- FPGA: Xilinx Spartan-7 (XC7S50)
- Tools: Vivado 2018.3, Xilinx SDK

## How It Works
Switches → AXI GPIO → MicroBlaze → UARTlite → Python → Live Waveform

## Switch Layout
- SW0 = Input A
- SW1 = Input B
- SW2+SW3+SW4 = Gate selector
  - 000 = AND
  - 001 = OR
  - 010 = NAND
  - 011 = NOR
  - 100 = XOR
  - 101 = XNOR
  - 110 = Half Adder

## How to Run
1. Program FPGA using Vivado
2. Run C code using Xilinx SDK
3. Disconnect SDK Terminal
4. Run python realtime_waveform.py
5. Flip switches to see live waveform!
