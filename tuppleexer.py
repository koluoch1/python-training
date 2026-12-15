#Tupple
days=('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')
# print(days)
print(days[2])
print(len(days))

# to replace Thursady to Th 1st Covert to list
days=list(days)
#Modfify the Thursday to Th
days[3]='Thur'
print(days)

days=tuple(days)
print(type(days))
print(days)