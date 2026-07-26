# Day8 class on December 4th 

print ("Welcome to Day 8 class")

# Code is already predefined, we can use that code just by using/calling the functions

# Number Functions are the fuctions, which help us to perform numerical tasks...Example -> To find out minumum and max numbers, in a given list of members
# We are not required to write the logic to find minimum and maximum numbers, instead we use functions and the list of numbers are processed by functions and gives the output i.e minimum and maximum numbers in a given input list.


# Syntax of Number function
# output = function_name(input)

# Some specific number funstions 

# 1.) Converts -ve number to +ve number, function name -> abs 

# a = - 30

# b = abs(a)
# print (b)

# OR 

# b = abs(-30)
# print (b)

# 2.) Max and Min numbers -> In a given list of numbers, we can get max and min numbers, function name -> max, min 

# result = max(10, 20, 30, 40, 50)

# print ("Maximum number is result_max = ", result)

# result1 = min(10, 20, 30, - 40, - 50)

# print ("Minimum number is result1_min = ", result1)


# Rather than hardcoding the numbers always, we can import any file and find the max and min number, using the numbers in the file as an input -> Practical use case

# Import concept -> Module/library

# Math is a module/library, were we can use different functions-eg ceil, floor functions, etc....

# Ceil -> rounds up the float number to higher integer value
# Floor -> rounds up the float number to loer integer value 

# import math
# var = 11.6
# res = math.ceil(var)
# print (res)

# import math
# var1 = 11.6
# res1 = math.floor(var1)
# print(res1)

# sqrt function, under math module. sqrt function we can find the sqrt of the value

# import math 
# var = 16
# res = math.sqrt(var)
# print(res)

# modf function is under math module, where modf is modular frequency

# res1 = math.modf(var)
# print(res1)

# log function is under math module

# import math
# var = 10
# res = math.log(var)
# print(res)

# res1 = math.log10(var)
# print(res1)

# res2 = math.log2(var)
# print(res2)

# cos, exp, pow -> functions under math module exp -> exponent

# import math 
# var = 30
# res = math.tan(var)
# print(res)

# res1 = math.cos(var)
# print(res1)

# exp -> e power of var 
# import math
# var = 2
# res = math.exp(var)
# print(res)

# pow -> 2 power of 5
# import math
# res= math.pow(2,5)
# print(res)

# To see what all functions are present inside a module/library -> print (dir(module_name)). dir -> functions, which will dispaly all the functions in a specified module/library

# import math
# print(dir(math))

# help function -> displays and explain what each function in a given module is used for 

# import math
# print(help(math))



# Random functions 

# import random 
# print(dir(random))
# print(help(random))

# shuffle -> Shuffle my list of names

# import random 
# names = ['aaa','bbb','ccc']
# random.shuffle(names)
# print(names)


# Choice -> Picks one element randomly 
# import random 
# names = ['aaa','bbb','ccc']
# res = random.choice(names)
# print(res)


# randrange -> generates a number randomly in a given range of values

# import random
# res = random.randrange(1,20)
# print(res)


# Lottery ticket game program

lottery = ['111', '222', '333', '444', '555']

import random

# Shuffle multiple times
random.shuffle(lottery)
random.shuffle(lottery)
random.shuffle(lottery)

res = str(input("Press ok to announce the 1st price result - "))
if (res == "ok"):
    res1= random.choice(lottery)
    print ("The first prize winner is - ", res1)

res = str(input("Press ok to announce the 2nd price result - "))
if (res == "ok"):
    res2= random.choice(lottery)
    print ("The second prize winner is - ", res2)

res = str(input("Press ok to announce the 3rd price result - "))
if (res == "ok"):
    res3= random.choice(lottery)
    print ("The third prize winner is - ", res3)