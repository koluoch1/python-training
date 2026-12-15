fruits={'Apple','Mango','Lemon','Banana','Oranges'}
print(fruits)
print(type(fruits))

#add
fruits.add("cherry")
print(fruits)

#update->add multiple items
fruits.update(['pineapple','watermelon'])
print(fruits)

#remove(item)
fruits.remove('Mango')
print(fruits)

#discard(remove item)

# .clear()clear all items
fruits.clear()
print(fruits)

days = {"monday","tuesday","wednesday","thursday","friday","saturday","sunday","sunday","sunday","sunday"}
print(days)

days.remove('friday')
days.remove('sunday')
print(days)

days.update(['friday','sunday'])
print(days)
