import serial
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from collections import deque

COM_PORT   = 'COM13'
BAUD_RATE  = 9600
MAX_POINTS = 50

A            = deque([0] * MAX_POINTS, maxlen=MAX_POINTS)
B            = deque([0] * MAX_POINTS, maxlen=MAX_POINTS)
OUT          = deque([0] * MAX_POINTS, maxlen=MAX_POINTS)
CARRY        = deque([0] * MAX_POINTS, maxlen=MAX_POINTS)
current_gate = ["NAND"]

ser = serial.Serial(COM_PORT, BAUD_RATE, timeout=1)
print("Connected to COM13!")
print("SW0 = Input A")
print("SW1 = Input B")
print("SW2+SW3+SW4 = Gate selector:")
print("  000=AND  001=OR  010=NAND")
print("  011=NOR  100=XOR 101=XNOR")
print("  110=HALF ADDER")
print("Flip switches to see live waveform!")

plt.style.use('dark_background')
fig, (ax1, ax2, ax3, ax4) = plt.subplots(4, 1, figsize=(12, 9))
fig.suptitle('FPGA Logic Analyzer', fontsize=14, color='white')

def animate(frame):
    while ser.in_waiting:
        try:
            line = ser.readline().decode().strip()
            if ',' in line and 'Ready' not in line:
                parts = line.split(',')
                if len(parts) == 5:
                    a    = int(parts[0])
                    b    = int(parts[1])
                    out  = int(parts[2])
                    carry = int(parts[3])
                    gate  = parts[4].strip()

                    A.append(a)
                    B.append(b)
                    OUT.append(out)
                    CARRY.append(carry)
                    current_gate[0] = gate

                    # Print readable output to terminal
                    if gate == "HADD":
                        print(f"A={a} B={b} | SUM={out} CARRY={carry} | Gate={gate}")
                    else:
                        print(f"A={a} B={b} | OUT={out} | Gate={gate}")

        except:
            pass

    x    = range(MAX_POINTS)
    gate = current_gate[0]

    # Plot Input A
    ax1.clear()
    ax1.step(x, list(A), where='post', color='cyan', linewidth=2)
    ax1.set_ylabel('SW0 (A)', color='cyan')
    ax1.set_ylim(-0.5, 1.5)
    ax1.set_yticks([0, 1])
    ax1.set_yticklabels(['LOW', 'HIGH'])
    ax1.grid(True, alpha=0.3)
    ax1.set_title(f'Gate Selected: {gate}', fontsize=12, color='white')

    # Plot Input B
    ax2.clear()
    ax2.step(x, list(B), where='post', color='yellow', linewidth=2)
    ax2.set_ylabel('SW1 (B)', color='yellow')
    ax2.set_ylim(-0.5, 1.5)
    ax2.set_yticks([0, 1])
    ax2.set_yticklabels(['LOW', 'HIGH'])
    ax2.grid(True, alpha=0.3)

    # Plot SUM or Output
    ax3.clear()
    ax3.step(x, list(OUT), where='post', color='lime', linewidth=2)
    if gate == "HADD":
        ax3.set_ylabel('SUM', color='lime')
    else:
        ax3.set_ylabel(f'{gate} OUT', color='lime')
    ax3.set_ylim(-0.5, 1.5)
    ax3.set_yticks([0, 1])
    ax3.set_yticklabels(['LOW', 'HIGH'])
    ax3.grid(True, alpha=0.3)

    # Plot CARRY
    ax4.clear()
    ax4.step(x, list(CARRY), where='post', color='orange', linewidth=2)
    if gate == "HADD":
        ax4.set_ylabel('CARRY', color='orange')
    else:
        ax4.set_ylabel('(carry=0)', color='gray')
    ax4.set_ylim(-0.5, 1.5)
    ax4.set_yticks([0, 1])
    ax4.set_yticklabels(['LOW', 'HIGH'])
    ax4.set_xlabel('Sample Number', color='white')
    ax4.grid(True, alpha=0.3)

    plt.tight_layout()

ani = animation.FuncAnimation(
    fig,
    animate,
    interval=300,
    cache_frame_data=False
)

plt.show()
ser.close()
print("Disconnected.")