# Day7 class on December 3rd 

print ("Welcome to Day7 class")

# In for loop we have range function 

# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# for i in nums:
#     print (i)

# OR using range functions 

# for i in range(1,11):
#     print (i)

# Note -> For printing 1 to 10, using range function starting point will be 1 and ending should be more than 1 i.e 11
# If we give range(11,1) -> Will not give any output, since starting range must be always less than ending range

# for i in range(-9,-3):
#     print (i)

# To print in the reverse manner -> At last put -ve value and 1st value will be 10, next 10-1 = 9..... 

# for i in range (10,0,-1):
#     print (i)

# Print all the even numbers between 1 to 50 

# for i in range(1,51):
#     if (i % 2 == 0):
#         print ("The number is even", i)
   
# While loop or conditional loop -> Loop will be keep on running until the condition is satisfied

# a = 10

# while (a > 0):
#     print (a)
#     a -= 1

# break, continue and pass
# break -> breaks/stops the loop or loop termination statement
# continue -> Iteration skip statement or Ignore the faulty iteration and continue the loop
# ignore -> ignore statemnet, keeps continuing


# a = [10, 20, 30, 40, 50]

# for i in a:
#     print (i)
#     break
    

# loop will be executed only once, 10 will be printed then the loop is breaked


# a = [10, 20, 30, 40, 50, 60]

# for i in a:
#     if (i == 40):
#         break
#     print (i)

# for i in a:
#     if (i == 40):
#         continue
#     print (i)

# for i in a:
#     if (i == 40):
#         pass
#     print (i)

# User name and password validation, maximum attempts is 3 

attempt = 3

while (attempt > 0):

    username = str(input ("Enter the username = "))
    password = str(input("Enter the password = "))

    if (username == "yatish" and password == "yatish@123"):
        print ("Entered username and password is correct, displays login screen")
        break
    
    else:
        print ("Retry again")
        attempt -= 1 
        print ("Number of attempts remaining is = ", attempt)
else:
    print ("you have exausted all the attemps, attempts left = ", attempt )        
    












