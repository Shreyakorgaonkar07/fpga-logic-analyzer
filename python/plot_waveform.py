import serial
import matplotlib.pyplot as plt

COM_PORT  = 'COM13'
BAUD_RATE = 9600
SAMPLES   = 30

ser = serial.Serial(COM_PORT, BAUD_RATE, timeout=2)
print("Connected! Flip SW0 and SW1 repeatedly...")

A, B, Y = [], [], []
count = 0

while count < SAMPLES:
    line = ser.readline().decode().strip()
    if ',' in line:
        parts = line.split(',')
        if len(parts) == 9:
            A.append(int(parts[0]))
            B.append(int(parts[1]))
            Y.append(int(parts[8]))
            count += 1
            print(f"Sample {count}: A={parts[0]} B={parts[1]} NAND={parts[8]}")

ser.close()
print("Done! Showing waveform...")

x = range(len(A))
plt.figure(figsize=(12, 6))

plt.subplot(3, 1, 1)
plt.step(x, A, where='post', color='cyan', linewidth=2)
plt.ylabel('SW0 (A)')
plt.ylim(-0.5, 1.5)
plt.yticks([0, 1], ['LOW', 'HIGH'])
plt.title('FPGA Logic Analyzer — NAND Gate Waveform')
plt.grid(True)

plt.subplot(3, 1, 2)
plt.step(x, B, where='post', color='yellow', linewidth=2)
plt.ylabel('SW1 (B)')
plt.ylim(-0.5, 1.5)
plt.yticks([0, 1], ['LOW', 'HIGH'])
plt.grid(True)

plt.subplot(3, 1, 3)
plt.step(x, Y, where='post', color='lime', linewidth=2)
plt.ylabel('NAND Out (Y)')
plt.ylim(-0.5, 1.5)
plt.yticks([0, 1], ['LOW', 'HIGH'])
plt.xlabel('Sample Number')
plt.grid(True)

plt.tight_layout()
plt.show()