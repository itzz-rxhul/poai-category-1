'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
# ----------------------------------------
# Model-Based Agent - Traffic Signal
# ----------------------------------------

class TrafficSignalAgent:

    def __init__(self):
        self.current_signal = "Red"

    def display(self):
        print("Current Signal:", self.current_signal)

    def next_signal(self):
        if self.current_signal == "Red":
            self.current_signal = "Green"

        elif self.current_signal == "Green":
            self.current_signal = "Yellow"

        elif self.current_signal == "Yellow":
            self.current_signal = "Red"


agent = TrafficSignalAgent()

print("=== Traffic Signal Simulation ===")

for i in range(6):
    agent.display()
    input("Press Enter to change signal...")
    agent.next_signal()

print("Simulation Finished")