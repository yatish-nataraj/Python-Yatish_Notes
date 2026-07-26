# Day12 class on December 29th

print ("Welcome to Day 12 class")

########### Functions in files 

###### The functions in files -> open(), read(), write(), append() and close()

## Steps -
# 1. open the file
# 2. read, write or append the file (r,w or a)
# 3. Close the file 

############################# Read function

# Open()-> Function which is used to open the file
# Inside open function -> r, at the beginning should be mentioned in order when the path has to be specified
# r at the last inside the open function is to mention read. And w & a respective to write and append. In read mode the file should be already present.

# fdata   = open(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\data.txt', 'r')

# Introduce read() function to read the data. Where var variable is inroduced
# var = fdata.read()

# the contents of the data.txt is stored in var, to read use print function
# print(var)

# The type of output is tring data
# print(type(var))

# To convert the data to list format -> Instead of read, use readlines  function
# var1 = fdata.readlines()

# print(var1)
 
# print (type(var1))

# Introduce close() function to close the file opened.
# fdata.close()


### The lists output which we get will be in this format -> ['aaa\n', 'bbb\n', 'ccc\n', 'ddd\n', 'eee\n', 'fff\n', 'ggg']

## If we want to remove \n we have to use append and strip to remove \n

# print(var1)

# data = []

# for x in var1:
#     data.append(x.strip('\n'))

# Prints the value without '\n'
# print(data)

############################### write Function 

### -> Even though, there is no file present we can create a file and store the data. In case there is already a existing file, with the data. The data can be over written

## Creating a new fileand storing the data 


########## Writing string into a file

# fdata = open(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\new.txt','w')

# data = """I am Yatish
# I live in Bangalore
# I love coding
# I will become AI Engineer in future
# """
# fdata.write(data)

# fdata.close()

################### Writing list into a file

# fdata = open(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\lists.txt','w')

# data = ['Yatish', 'Bangalore', 'India']

#fdata.writelines(var)
### But the output is YatishBangaloreIndia, for this use \n at last of each variables, but if the number of elements are 100's

## If we need one line after the another, use the logic below

# var = []
# for i in data:
#     var.append(i+'\n')

# # For str, use write() function. For lists, use writelines() functions
# fdata.writelines(var)
    
# fdata.close()

## Now if we want to add any additional lines to an exisisting file, say for lists.txt -> Without overwritting


###################### Append Function 
## Using append function -> We can overwrite the data in the existing text file

# fdata = open(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\lists.txt','a')


#Now the previous data is overwritten by data below

# data = ['aaa', 'bbb', 'ccc']

# var = []
# for i in data:
#     var.append(i+'\n')

# fdata.writelines(var)

# fdata.close()

######### Program -> Refer the program on December 15th video

# ===========================================================================================

#################### Json files 

### Json files -> read, write and append a Json file 

### For json, we need to import module, at the 1st file

import json

### Creating/writing a json file

# fname=open(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\test.json', 'w')

# info = {
#     'name': "Yatish",
#     'city': "Bangalore",
#     'year': "1995"
# }

# ## json.dump function is used to write the data to the file

# json.dump(info, fname)

# fname.close()

## reading the data from json file

# fname = open(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\test.json', 'r')

# info = json.load(fname)

# fname.close()

# print(info)

############## Example of json

## Example -> to extract information like username and password, which is stored in json format (In real time, config files will be in json foramt)

# fname = open (r'C:\Users\Yatish Nataraj\Desktop\Python Projects\config.json','r')

# info = json.load(fname)

# fname.close()

# print("Username is -", info["username"])
# print("Password is -", info["password"])


















