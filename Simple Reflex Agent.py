'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
# ----------------------------------------
# Simple Reflex Agent - Automatic Door
# ----------------------------------------

def simple_reflex_agent():
    print("=== Automatic Door System ===")

    person = input("Is a person near the door? (yes/no): ").lower()

    if person == "yes":
        print("Action: Door Opened")
    elif person == "no":
        print("Action: Door Closed")
    else:
        print("Invalid Input")

# Main Program
simple_reflex_agent()