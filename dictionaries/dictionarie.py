person={
    'name':'Alex',
    'age':30,
    'city':'Kisumu',
    'id':234454556,
}
print(person)
print(type(person))

# display values
print(person['name'])
print(person['city'])

#add
person['state']='Kenya'
print(person)

#update
person['age']=40
print(person)

#add occupation
person['occupation']='Engineer'
print(person)

#del
del person['city']
print(person)


#dictionary methods
#.keys()->displays a list of all keys
print(person.keys())
#.values()->displays a list of all the values
print(person.values())
#.items()->displays a list of tuples of all items
print(person.items())
#.get(key)->displays the value of the specific key
print(person.get('age'))
