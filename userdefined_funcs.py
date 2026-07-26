# Day13 class on January 2nd

print ("Welcome to Day 13 class")

###### User defined functions 

### Format for user defined functions 

# Name of the fuction is yatish (user defined function), named of the fuction should be mentioned using def

# def yatish(a,b,c):

# Inside the block, mention the purpose of the defined function, as in this example is to add 3 variable
    # res = a+b+c
    # res1= a-b-c
    # res2= a*b*c
# return is mandatory, without mandatory we cannot print the result or the output of the function
# Multiple operations like subraction, mulltiplication requires multiple return, seperated bu commas. Reason -> A function should contain only one return statement
    # return res,res1,res2

########## Example - using the created yatish function

# var = yatish(10,20,30)

# print(var)

#===================================================================================================================================

##### Local and Global variables 

### Global variable -> Are the variables, which are defined outside the functions (function block). And this variable can be used anywhere.
### Local variables -> Are the variables, which are defined inside the functions (function block). Can be used only within that function block, we should make it global in order to use where ever we want


### Example1 for Global variables 

# defining a variable outside the test (function) block, and is getting printed where


# var = "yatish"
# def test(a,b,c):
#     res = a+b+c
# The variable defined outside the block is getting printed inside the block 
#     print("The variable defined outside the block is and is getting printed inside the function block =", var)
#     return res

# result = test(1,2,3)

# print(result)

# The variable defined outside the block is getting printed ouside the block 
# print("The variable defined outside the block is and is getting printed outiside the function block =", var)

### Eaxmple for local variables

# defining a variable inside the test (function) block, and is getting printed where


# def test(a,b,c):
# Defining a vraibale inside the function block
    # global variable
    # variable ="yatish"
    # res = a+b+c
# The below statement will print, as the variable is called inside the function block -> Local variable
#     print(" The result if the variable is defined inside the block =", variable)
#     return res

# result = test(1,2,3)
# print(result)


# The below statement will not be printed, as the variable is called inside the function block -> Local variable. To make the below line print we have to make the variable Global, refer line 61
# print(" The result if the variable is defined inside the block,but we can print the defined variable anywhere using global =", variable)

# ===============================================================================================================================================================================

### Types of functions 

## 4 types of functions -> 

# 1.) Required and positional argument function

# def test(a,b):
#     res = a + b
#     return res

## There are 2 arguments in the function, hence we have to pass only 2 arguments while using test function -> Required
## The arguments passed will be in the order -> Position
## Example below 

# res = test(10,20)
# print(res)

## Note -> a,b = arguments 10,20 = values

## From the above example, we can only pass 2 arguments (as per defined test function). We pass more or less than 2 arguments we get error.
## The arguements defined in test and the example above, a = 10 & b = 20. ie will be in the order as deined in the test function 

# 2.) Required and non positional  keyword argument function

# def test(a,b):
#     res = a + b
#     return res

# res = test (b=15, a=20.5)
# print(res)

## There are 2 arguments in the function, hence we have to pass only 2 arguments while using test function -> Required
## The arugements a,b can swap the values, doesnot require to be in the position as defined in the test function. But we have to explicitly mention as per the line 105. Like keyword=value format.

# 3.) Default argument function 

# def test(a,b,c=10):
#     res = a + b +c 
#     return res

# res = test(a=10,b=20)
# print (res)

## Test function is defined with 3 arguments.
## Example we can set a value to one of the argument (for making it is an default value) and mention values for the remaining arguments. As mentioned in the above eaxmple.
## In the above example, we have made c = 10, in test function (default). And used a & b values with different values.
## In case the default value is again mentioned in line 117, the default value will be overwritten.

# 4.) Variable argument function 

# def test(a,b,c):
#     print(a)
#     print(b)
#     print(c)

## The purpose of this user defined test function, is just to print the arguments that are passed. In such cases, no return is required.Return is required, whenever the functions involving any operations, calculation, etc

# test(1,2,3)

## In the above examples, there are 3 arguments. Hence we can pass 3 values and it's printed 
## When passing more than 3 arguments.

# def test(a,b,*c):
#     print(a)
#     print(b)
#     print(c)


# test(1,2,3,4,5,6,7,8)

# Now, in this case when I mention *c . Values 1,2 are considered as a and b. Rest all the values are considered as c(in tupple )

# Now passing only one argument (*data), then we can pass any number of values that will be represented in tupple.
# Singlr star -> variable lenght arguments

# def test(*data):
#     print(data)
   

# test(1,2,3,4,5,6,7,8)

## Similarly mentioning **data -> Keyword arguments (KWargs)(we have to use 2 stars)

# def test(**data):
#     print(data)
   

# test(x=10,y=20,z=30)

## The output will be printted in dictionary format

#================================================================================================================================================

########    User defined modules

## Modules -> Collection of multiple functions
## User Defined modules -> Collection of multiple user defined functions 

## Example -> creating a module file(It's a python file)

## Now we have to import the module, in order to use the user defined function from the user defined module 

# import module

# res =  module.add(1,2,3)
# print(res)
 
###### OR alias name

# import module as m

# res = m.add(1,2,3)
# print(res)

# res = m.sub(5,1,0.5)
# print(res)

##################################### Another way of importing the functions (Importing from keyword)
## We will be having 100's of fnctions in one module, but we will be using only 1 function. Now it's not required to import a module with 100's functions. Here is the alternative approach


## Now only add function will be imported from the user defined module 

# from module import add

# ## module_name.function_name os not required, when we use from keyword

# res = add(1,2,3)
# print(res)


from module import add, sub

res = add (1,2,3)

print (res)

res1 = sub (5,1,0.5)

print(res1)


 
