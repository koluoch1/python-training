# 4.Given a variable value that could be of any type, write a conditional statement that:
# Prints "String Detected" if value is a string.
# Prints "Integer Detected" if value is an integer.
# Prints "Unknown Type" for any other type.

x='hello'
if type(x)==str:
    print("String Detected")
elif type(x)==int:
    print("Integer Detected")
else:
    print("Unknown Type")