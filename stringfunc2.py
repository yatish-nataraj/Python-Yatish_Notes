# Day10 class on December 9th 

print ("Welcome to Day 10 class")

# String functions - PART1
# Stripping functions -> Remove 

# var = "@@@@@@@@@@@@@@@yatish@@@@@@@@@@@@nataraj@@@@@@@@@@@@"

# print("Original Variable is = ", var)

# # lstrip -> removes "@" from Left hand side, till no @ is not found
# res = var.lstrip('@')
# print(res)

# # rstrip -> removes "@" from Right hand side, till no @ is not found
# res1 = var.rstrip('@')
# print(res1)

# # strip -> removes @ from both left and right side, till no @ is not found
# res2 = var.strip('@')
# print(res2)

# # replace -> replaces @ wherever present in the string variable, with null ''
# res3 = var. replace('@', '')
# print(res3)


# Example -> By mistake if we entered spaces between the password

# Removing the extra spaces between the password 
# password = "    Yatish@  123   "

# print("Actual password entered is = ", password)


# # In this case, I am removing all the spaces->' ' between the password string and replacing with the null character-> ''
# pas = password.replace(' ','')
# print ("Correct password is = ", pas)

# # Remove \n 

# var1 = "Yatish\n"

# # rstrip removes \n from right side
# res = var1.rstrip('\n')
# print(res)

# Example -> Replace yatish with someone; Directly Yatish cannot be replaced with someone, first convert Yatish to yatish, using var.lower(). Then replace with someone -> replace('yatish','someone')

# var = """
# Yatish 
# stays 
# in 
# Bangalore
# """

# res = var.lower().replace('yatish','someone')
# print(res)

# Startswith and Endswith functions in string functions -> results will be in True/False

# var = "Yatish stays in Bangalore"

# # THE VARIABLE STARTS WITH Yatish. result will be false, since in var -> Yatish not matching with startswith('yatish'):- It's case-sensitive
# res = var.startswith('yatish')
# print(res)

# # THE VARIABLE END SWITH Bangalore, and matches the case. Hence the result is true
# res1 = var.endswith('Bangalore')
# print(res1)

# Example tp verify domain name -> gmail.com

# var="yatish@gmail.com"
# res = var.endswith('@yahoo.com')
# print(res)

# Example to validate the E-mail adress
    
# while(True):
    
#     var=input(str("Enter the email address = "))
    
#     if (var.endswith('@gmail.com') == True):
#         print("Entered email address is valid")
#         break       
#     else:
#         print("Enter the correct email address")

# Split function -> Used to split the variable
# splits a string into individual words using spaces as the delimiter, converting it into a list

# var ="My name is yatish"
# res=var.split(' ')
# print(res)

# date = "10-12-2025"
# res = date.split('-')
# print(res)

# join function -> opposite of split function. joins the strings in the list to form a bigger string

# date = ['10', '12', '2025']

# res= '-'.join(date)
# print(res)

# var = ['a', 'b', 'c', 'd']
# res1 = ''.join(var)
# print(res1)

# Count function -> How many times a letter/character/word in present in a string 

# In this case it is counting for word 'san', which doesnot matches with any string on the var. 
# var = "hi SAn hello sAn bye San"
# res = var.count('san')
# print(res)

# Now making all in lower count and then count the word in the variable

# var = "hi SAn hello sAn bye San"
# res = var.lower().count('san')
# print(res)

# Example -> To find if my ID is duplicated or not -> Logic, if count is more than 1, dulpicated

# This Example, see after files topic, below is the method using hard coded method 

# var = ['emp123', 'emp123', 'emp345']
# res = var.count('emp123')
# print(res)

# if (var.count('emp123') > 1):
#     print("Employee ID is duplicated")

# else:
#     print("No duplicated Employee ID")

# Index function -> On which position a word starts in a string 

# var ="I am learning python"
# res = var.index('python')
# print(res)

# Validation functions -> isalpha(), isdigit(), isalnum(), isupper(), islower()  -> True/False output"

# isalpha() -> If the string is only alpahbets (no numbers or any special character and no blank space as well) -> only alphabet validation

# var ="sjhvchsvchs"
# res = var.isalpha()
# print(res)

# isdigit -> If the string is only numbers (  no special character no blank space as wel -> only number validation

# var ="672365537" # series of numbers, like mobile numbers, employee ID, is considered as string
# res = var.isdigit()
# print(res)

# isalnum -> combination of numbers and alphabets (no special characters and space in a string) -> combination of number and alphabet validation

# var = "1224hhhhd"
# res = var.isalnum()
# print(res)

# isupper -> Validated only  upper case -> should contain only upper case, even if it contains space, num, special character the result will be true. If any single small letter is pressnt the result will be False

# var = "HHHSJNLWFLR  ##### $#$%$%$^&&**886655 "
# res = var.isupper()
# print(res)

# is lower -> Validates only small letters, just opposite to isupper

# var = "123ahhd @@@"
# res = var.islower()
# print(res)



        

    

