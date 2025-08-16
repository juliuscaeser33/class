#Task 1
# The user types in two numbers. 
# Find the sum of all even, 
# odd numbers 
# and multiples of 9 in the specified range, 
# as well as arithmetic mean of each group.

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

if num1 > num2:
    num1, num2 = num2, num1

groups = {
    "Even": {"sum": 0, "count": 0},
    "Odd": {"sum": 0, "count": 0},
    "Multiple of 9": {"sum": 0, "count": 0}
}

for num in range(num1, num2 + 1):
    if num % 2 == 0:
        groups["Even"]["sum"] += num
        groups["Even"]["count"] += 1
    else:
        groups["Odd"]["sum"] += num
        groups["Odd"]["count"] += 1
    if num % 9 == 0:
        groups["Multiple of 9"]["sum"] += num
        groups["Multiple of 9"]["count"] += 1

for name, data in groups.items():
    mean = data["sum"] / data["count"] if data["count"] else 0
    print(f"{name}: sum = {data['sum']}, mean = {mean}")


#Task 2
# The user types in the length of a line and a symbol to fill the line.
#  Print a vertical line made out of the typed in symbol of the specified length.

# For instance, if the typed in number and symbol are 5 and %, the output will be as follows:

# %
# %
# %
# %
# %
# Ask the user for the length of the line

length = int(input("Enter the length of the line: "))
symbol = input("Enter the symbol to use: ")
for _ in range(length):
    print(symbol)

#Task 3
# The user types in numbers. 
# If the number is greater than 0, print "Your number is positive";
#  if it is less than zero, print "Your number is negative";
#  if it is equal to 0, print "Your number is equal to zero."
#  When the user types in 7, the program stops and prints "Good bye!"


num=int(input("enter the number:"))
if num>0:
    print("Your number is positive")
if num<0:
        print("Your number is negative")
if num==0:
    print("Your number is equal to zero")
else:
     if num==7:
          print("Good bye!")


#Task 4
# The user types in numbers. 
# The program must calculate their sum and find the maximum and minimum.
#  When the user types in 7, the program stops and prints "Good bye!".

# Sum, max, and min of entered numbers. Stop when user types 7.

# Initialize an empty list to store the numbers

# Task: Sum, max, and min of entered numbers. Stop when user types 7.

# Initialize an empty list to store the numbers
numbers = []

while True:
    n = int(input("Enter a number (7 to stop): "))
    if n == 7:
        print("Good bye!")
        break
    numbers.append(n)
if numbers:
    total = numbers[0]
    maximum = numbers[0]
    minimum = numbers[0]

    for num in numbers[1:]:
        total += num
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num

    print("Sum:", total)
    print("Max:", maximum)
    print("Min:", minimum)

