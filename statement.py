# If-else statements: Compare two numbers
if 20 > 10:
    print("20 is greater") # Excecutes when a condition is TRUE
else:
    print("20 is less") # Excecutes when a condition is TRUE

# Store the password entered by the user
password = "Admin123"

# Store the correct password
correct_password = "Admin123"

# Check whether the entered password matches the correct password
if password == correct_password:
    print("Access Granted")  # Display if the password is correct
else:
    print("Access Denied")   # Display if the password is incorrect



# Check if the temperature is above 30
# If it is above 30, print "Too hot"
# Otherwise, print "Normal temperature"

# Store the temperature in a variable
temperature = 35

# Check if the temperature is above 30
if temperature > 30:
    print("Too hot")
else:
    print("Normal temperature")


    # If-elif-else statement

# Check the age and display the appropriate age group
# Age above 60: Old
# Age above 25: Adult
# Age above 14: Teenager
# Otherwise: Child

# Store the age in a variable

age = 80

# Check if age is above 60
if age > 60:
    print('Old')

# Check if age is above 25
elif age > 25:
    print('Adult')

# Check if age is above 14
elif age > 14:
    print('Teenager')

# If none of the above conditions are true
else:
    print('Child')


# Check the temperature and display the appropriate message
# Temperature above 40: Too hot
# Temperature above 25: Normal temperature
# Temperature above 15: Warm temperature
# Otherwise: Cold temperature

# Check the temperature and display the appropriate message

# Store the temperature in a variable
temperature = 35

# Check if the temperature is above 40
if temperature > 40:
    print("Too hot")

# Check if the temperature is above 25
elif temperature > 25:
    print("Normal temperature")

# Check if the temperature is above 15
elif temperature > 15:
    print("Warm temperature")

# If none of the above conditions are true
else:
    print("Cold temperature")

    #input function(Asks the user to enter their details)
     
# Ask the user to enter their name
my_name = input("Enter Your Name: ")

# Display the name entered by the user
print(my_name)