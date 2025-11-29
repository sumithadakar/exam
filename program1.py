import sys
if len(sys.argv) != 5:
    print("Usage: python program1.py <employee name> <rating> <bonus> <percentage>")
    sys.exit(1)

name = sys.argv[1]
rating = sys.argv[2]
bonus = float(sys.argv[3])
percentage = float(sys.argv[4])

annual_salary = 50000 
annual_bonus = annual_salary * 0.1

print(f"Employee Name: {name}")
print(f"Rating: {rating}")
print(f"Bonus: {bonus}")
print(f"Percentage: {percentage}")

if rating.lower() == "unsatisfied":
    print(f"{name} has unsatisfied work")
else:
    print(f"{name} is eligible for bonus: {annual_bonus}")
