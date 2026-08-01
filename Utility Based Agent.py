'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
# ----------------------------------------
# Utility-Based Agent - Restaurant Selection
# ----------------------------------------

restaurants = {
    "Restaurant A": 70,
    "Restaurant B": 95,
    "Restaurant C": 82,
    "Restaurant D": 88
}

print("=== Restaurant Recommendation ===")

print("\nAvailable Restaurants\n")

for name, utility in restaurants.items():
    print(name, "-> Utility Score:", utility)

best = max(restaurants, key=restaurants.get)

print("\nBest Restaurant:", best)
print("Utility Score:", restaurants[best])