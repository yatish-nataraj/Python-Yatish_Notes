# Day5 class on December 1st 

print ("Welcome to Day5 class")

# Operators 

# Operators -> Performs operations, like +, -, % , etc 

# Type of operators -> Arithmatic, logical, comparision, ternary operators, Assignment operator, Membership operator 

# Arithmatic operators -> +, -, *, /, %, **, //

a = 10
b = 3

result = a + b
print ("Addition of a and b = ", result)

result = a - b
print ("Subraction of a and b = ", result)

result = a * b 
print ("Multiplication of a and b = ", result)

# "/" Normal division (Multiple level division)
result = a / b 
print ("Division of a and b = ", result)

# "%" gives the remainder (One level divison)
result = a % b
print ("Modulus of a and b = ", result)

# "//" gives the quotent (One level)
result = a // b
print ("a // b = ", result)

# "**" This is the power operator 
result = a**b
# 10 Power 3
print ("10 power of 3 = ", result)

# Comparision Operator (Output will be always TRUE or FALSE) -> >, <, >=, <=, ==, !=

a = 10
b = 10

result = a > b
# result is false, since a is not greater than b 
print (result)

result = a < b 
# result is false, since a is not smaller than b 
print (result)

result = a >= b
# result is True, since a is greater than equal to b
print (result)

result = a <= b
# result is True, since a is less than equal to b
print (result)

result = a == b
# result is Ture, since a is equal to b 
print (result)

result = a != b 
# result is False, since a is not equal to b 
print (result)

# If we compare two strings, it compares the ASCII value of the string
# We usually never use it, 
a = "Yatish"
b = "Fool" 

result = a > b 
print (result)

a = 5
b = 1

result = a >= b 
# The result is True, since a is greater than b. Any one condition should be met, example -> a should be greater than b or a should be equal to b. In this situation a is greater than b, hence the result is True
print (result)

# Logical operator -> AND, OR, NOT 

# assignment operator 

# Assignment Operator -> Increment (+), Decrement (-)

a = 5 
# Increment Operator
# a = a + 1 or  a += 1

a += 1
# Increment the value by 1
print (a)

# Decrement Operator 
# a = a - 1 or a -= 1

a = 5
a -= 1
# Decrement the value by 1
print(a)

# Membership operator -> in , not in 
# To check if the sub-string is present inside the string or not --> Result will be True or False 

var = "I am learning Python"
result = "python" in var

# in -> checks if Python is present in var, it is case sensitive 

print (result)

var = "I am learning Python"
result = "Java" not in var

# not in -> Checks if Java is not present in var

print (result)

# in and not in used to even check the space 

var = "Password@123"
result =  " " in var
# checks if space is present in var 
# result will be False, since the var string does not have any space 
print (result)