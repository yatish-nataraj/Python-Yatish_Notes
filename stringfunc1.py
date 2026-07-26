# Day9 class on December 8th 

print ("Welcome to Day 9 class")

# Strings concept 

# position of a each character in a string is called as index Eg - "STRING" Index 0 = S, Index 1 = T..... -2 = N, from last starts from index -1, but from 1st starts from index 0 
# Space is included in indexing 

# Below shows to print a single character in a given string 
# var = "Python is very easy"
# print (var[0])
# print (var[-2])
# print(var[-5]) # -5 is empty index, as shown in the result

# Below shows to print a range of given character in a given string 
# var = "Python is easy" 
# print(var[0:3]) # prints the 0 to 3rd character in a given string #3rd Character is omitted
# print (var[1:4]) # 4th character is omitted
# print(var[-4:-1]) # This omits to print -1 index
# print(var[-4:]) # -1 index is not omitted, -4: -> since after y there is no other string, hence to print last 4 characters, use -4:
# print(var[-3:])
# print (var[:3]) # prints first 3 characters
# print(var[:]) # prints the entire string -> from begining till end characters

# email_ID = "yatish.nataraj@gmail.com"

# res = email_ID[0:6] #6th character is ommitted
# res1 = email_ID[7:14] # 14th character is ommitted
# print("First name is - ", res)
# print ("Second name is - ",res1)


# Concatination operator in a string -> concatination only works for strings, one string and other number fails. Use both strings -> concatinate, both numbers -> addition

# var1 = "abc"
# var2 = "efg"

# res = var1 + var2
# res1 = var1  + " Yatish " +  var2
# print("Concatination of var1 and var2 is = ", res)
# print(res1)

# practical implementation -> merging multiple files, file1 and file2 contents in a single file, res / Merging the file contents 

# file1 = """
# hi 
# how 
# are
# """

# file2 ="""
# you 
# doing
# good
# """
# res = file1 +file2
# print(res)

# Duplication operator -> *

# var = "India"
# res = var * 5 # var is duplicated, 5 times
# print(res)

# string functions 

# var = "PyThOn Is EaSy"
# print("Original = ",var)

# # capitalize -> Converts the first character of the variable/string in upper case and rest all in lower case
# res = var.capitalize()
# print("capitalize formart is =" ,res)

# # title -> Converts all the word's first letter in upper case, rest all in lower case
# res1 = var.title()
# print("tile format is = ", res1)

# # upper -> converts all the character into upper case
# res2 = var.upper()
# print ("upper format = ", res2)

# # lower -> converts all the character into lower case

# res3 = var.lower()
# print ("Lower format = ", res3)

# # swapcase -> converts all the upper case in a var to lower case and all the lower case in var to upper case 

# res4 = var.swapcase()
# print("Swap format = ", res4)

# Example 

var = "I am very lucky"

res = "Lucky" in var

print(res) # False, since "lucky" is case senitive, not matching with var and res

res1 = "lucky" in var.lower()

print(res1) # True, matched lucky as it is same in var and res1

