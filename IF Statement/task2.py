# 2.Take as input from a user the temperature if the temperature is
# above 30°C display “The temperature is too high”,if the temperature is
# above 15 display “Normal temperature” otherwise display “Cold temperature”

temperature = float(input("Enter the temperature: "))

if temperature > 30:
    print("The temperature is too high")
elif temperature > 15:
    print("Normal temperature")
else:
    print("Cold temperature")