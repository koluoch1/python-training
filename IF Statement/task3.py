# Write a Python program that checks if a variable x is between 10 and 20 (inclusive)
# and if another variable y is greater than 100. If both conditions are true, print
# "Conditions met", otherwise print "Conditions not met"

x = int(input("Enter the value of x: "))
y = int(input("Enter the value of y: "))

if x >= 10 and x <= 20 and y > 100:
    print("Conditions met")
else:
    print("Conditions not met")
