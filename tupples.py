# Create a tuple of fruits
fruits = ('Apple', 'Banana', 'Mango', 'Grapes', 'Strawberries')

# Display the tuple
print(fruits)

# Check the data type
print(type(fruits))

# Access the second item
print(fruits[1])

# Access items from index 1 to 3
print(fruits[1:4])

# Convert the tuple into a list
fruits = list(fruits)
print(type(fruits))

# Modify the tuple (change Strawberries to Lemon)
fruits[4] = 'Lemon'
print(fruits)

# Convert the list back into a tuple
fruits = tuple(fruits)
print(fruits)


# # Add Watermelon at the end of the tuple
# fruits = fruits + ('Watermelon',)

# # Display the updated tuple
# print(fruits)


#convert to list type
fruits=list(fruits)
fruits.append('Watermelon')
print(fruits)

fruits=tuple(fruits)
print(fruits)