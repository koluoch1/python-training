# Take three inputs from a user, separately. Print the largest of the numbers.
# Hint: Determine what type of data is taken in as input.

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
num3 = int(input("Enter the third number: "))

largest = max(num1, num2, num3)

print("The largest number is:", largest)