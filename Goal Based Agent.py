'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
# ----------------------------------------
# Goal-Based Agent - Robot Navigation
# ----------------------------------------

class RobotAgent:

    def __init__(self, start, goal):
        self.position = start
        self.goal = goal

    def move(self):

        while self.position != self.goal:

            if self.position < self.goal:
                self.position += 1
                print("Robot moved Forward ->", self.position)

            elif self.position > self.goal:
                self.position -= 1
                print("Robot moved Backward ->", self.position)

        print("\nGoal Reached Successfully!")


print("=== Goal Based Agent ===")

start = int(input("Enter Starting Position: "))
goal = int(input("Enter Goal Position: "))

robot = RobotAgent(start, goal)

robot.move()