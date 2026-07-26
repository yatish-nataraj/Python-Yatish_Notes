# Day15 class on January 8th

print ("Welcome to Day 15 class")

### Regular expression is extracting the data, based on the matching pattern
### Module -> re

## Without regular expression, data extraction will be tedious. Example below we need to extract the mobile numbers without regular expression.

# var = "My mobile number is 9964542996 and 8904708436 and 9901006929abc"

## Split function -> breaks the var string, into substrings and stores it in the list
# temp = var.split()
# print(temp)

## Pickup each values extracted from the split (ie from the list)
# for x in temp:
#     if(len(x)==10 and x.isdigit()):
#         print(x)

#=====================================================================================================================================================

### With regular expression (re module), we have many built in functions -> match, search, findall, sub and ++ anchors 

### Mote - Regular expression only works for string variables only ( Reguar expressions are case sensitive)
### To make case insensitive -> re.search(r"python", text, re.IGNORECASE)

import re,numbers

# var = "today python is easy to learn and I love python and python rocks and I am Yatish and I love Yatish"

## 1.) Match function -> 1st subtring of the string variable is matched

## If today is the 1st element in the string variable, the prints the output with it's index position else none as the output 
# res = re.match('today',var)
# print(res)

# res = re.match('python',var)
# print(res)

## 2.) Search function -> Finds the substring anywhere in the variable but only 1st occurance 

# res = re.search(r'yatish', var,re.IGNORECASE)
# print(res)

## 3.) findall function -> search the substring anywhere in the variable, but all occurances 

### Note - Prints all the occurance and stores in the list

# res = re.findall('python', var)
# print(res)

### Examples 

# var = " My mobile numbers are 2276, 9964542996 other number is 89064542996 and dummy number is 7856324761abc and 7856324761xyz"

## To pick all the mobile numbers 


## [0-9] -> Picks numbers 0 to 9 and  [10]  numbers back to back -> 
# pat = '[0-9]{10}'
# res = re.findall(pat, var)
# print(res)

# var = "my fav dest places are SINGAPORE and MALDIVES and LOSVEGAS and BALI and GOA and MUNNAR and MYSORE"

## To search all the capital words

## [A-Z] -> Prints capital letters from A to Z {3,} -> minumum 3 capital alphabets and max till infinite 
# pat = '[A-Z]{3,}'
# res = re.findall(pat,var)
# print(res)

# var = """
# KEERTHANA id is ABC1234
# ANUSHA id is XYZ9875
# MAINAK id is PQE4545
# """

## Find all the names and the ID's 

# patn = '[A-Z]{4,}'
# patid = '[A-Z]{3}[0-9]{4}'

# names = re.findall(patn,var)
# print("Names are -", names)
# ID = re.findall(patid,var)
# print("ID's are - ", ID)


# var = """
# India ip address is 192.3.4.67
# Australia ip address is 23.123.5.4
# Canada ip address is 165.211.90.43 and 1.45.78.65
# """

## Pick all the country names and IP addresses 

# patn = '[A-Z]{1}[a-z]{4,}'
# pat = '[0-9]{1,3}[.][0-9]{1,3}[.][0-9]{1,3}[.][0-9]{1,3}'

# names = re.findall(patn,var)
# IP = re.findall(pat,var)

# print("Country names are - ", names)
# print("IP's are - ", IP)

# var = """
# 16.09.2000 and email is chethanasonami16092000@gmail.com
# 26/11/1994 and email is dipALioj@reddiff123.com
# 26-04-2000 and email is JayaShreebharathi10@YAhoo.com
# """

## Pick all the DOB and mail ID's 

# patd = '[0-9]{1,2}[^A-Ba-b0-9][0-9]{1,2}[^A-Ba-b0-9][0-9]{4}'
# res = re.findall(patd,var)
# print("DOB's are -",res)

# patn = '[A-Za-z0-9]{1,}[@][A-Za-z0-9]{1,}[.]com'
# res1 = re.findall(patn,var)
# print("Mail ID's are - ", res1)

########### Program to determine password valiation

#Min length - 8
#One Capital
#one small
#one special
#one number

# passwd = str(input("Enter the password="))

# Passwdlen = len(passwd)
# print(Passwdlen)

# passwdcap = len(re.findall('[A-Z]',passwd))
# print(passwdcap)

# passwdsm = len(re.findall('[a-z]',passwd))
# print(passwdsm)

# passwdsp = len(re.findall('[^A-Za-z0-9]',passwd))
# print(passwdsp)

# passwdnu =len(re.findall('[0-9]',passwd))
# print(passwdnu)

# if(passwdcap>0  and passwdsm>0 and passwdsp>0 and passwdnu>0 and Passwdlen>8):
#     print("Password is valid")

# else:
#     print("Password is not")