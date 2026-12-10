# Convert strings to integers and add them
first = int("1000")
second = int("2000")

total = first + second
print(total)

# Round a float to 2 decimal places
price = 1234.5678
rounded_price = round(price, 2)
print(rounded_price)

number = 566

# Convert to string for slicing and concatenation
number = str(number)
print(type(number))  # <class 'str'>

# Insert a decimal point: "56" + "." + "6"
number = number[:2] + "." + number[2]
print(number)  # 56.6

# Convert back to float
number = float(number)
print(type(number))  # <class 'float'>
print(number)