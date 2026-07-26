# Day14 class on January 7th

print ("Welcome to Day 14 class")

## Using OS module in Python, we can control the basic functionalty of the OS . Example - Creating, deleting files/folders, etc 

## Import os and shutil (Shell utility) -> For OS module 

import os, shutil

### 1.) Access a file or folder -> Access function (os.access), if file is present -> True, else -> False 


# res = os.access (r'C:\Users\Yatish Nataraj\Desktop\Python Projects\test.json', os.F_OK)
# print(res)

### 2.) Delete the file -> remove function (os.remove)

# os.remove (r'C:\Users\Yatish Nataraj\Desktop\Python Projects\dummy.txt')

### 3.) mkdir -> Create the folder -> mkdir function (os.mkdir)

# os.mkdir (r'C:\Users\Yatish Nataraj\Desktop\Python Projects\dummy')

### 4.) rmdir -> Deletes a empty folder -> rmdir function (os.rmdir)

## Note -> Deletes only the empty folder only

# os.rmdir (r'C:\Users\Yatish Nataraj\Desktop\Python Projects\dummy')

### 5.) rmtree -> remove the folder recurssively (when the folder is not empty) -> rmtree function (shutil.rmtree)

# shutil.rmtree(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\dummy')

### 6.)  makedirs -> Creating recursive folders (folder inside a folder) -> makedirs function (os.makedirs)

# os.makedirs(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\dummy\dummy1\dummy2')

### 7.) open -> Creating a file -> open function (file function)

# fvar = open(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\dummy.txt', 'w')

# data =" My name is Yatish "

# res = fvar.write(data)

# fvar.close()

### This is to verify, if the contents are written into the file or not

# fvar = open(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\dummy.txt', 'r')

# res = fvar.read()
# print(res)

# fvar.close()

### 8.) rename -> Renaming a file -> rename function (os.rename)

## We can rename both files and folders

# os.rename(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\dummy.txt', r'C:\Users\Yatish Nataraj\Desktop\Python Projects\dummy1.txt')

# os.rename(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\dummy', r'C:\Users\Yatish Nataraj\Desktop\Python Projects\dummy1')

### 9.) getcwd -> to get the current folder path \ pwd -> getcwd function (os.getcwd())

# res = os.getcwd()

# print(res)

### 10.) listdir -> Lists all the files and folders present in a directory -> listdir function (os.listdir())

## gives the info of the current working directory

# res = os.listdir()
# print(res)

## For a given directory -> Mention the path 

# res = os.listdir(r'C:\Users\Yatish Nataraj\Downloads\Documents')
# print (res)

### 11.) chdir > Change the directory -> chdir functions (os.chdir)

# print ("Before shifting my path - ", os.getcwd())
# # To list the contents inside the directory, use 
# print (os.listdir())

# os.chdir(r'C:\Users\Yatish Nataraj\Downloads\Documents')

# print ("After shifting my path - ", os.getcwd())
# # To list the contents inside the directory, use 
# print (os.listdir())

### 12.) Copying files from one location to another location -> shutil.copy function (copy and paste)

# shutil.copy(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\test.txt',r'C:\Users\Yatish Nataraj\Downloads\Documents\test.txt')

### 13.) move the files and folders -> shutil.move function (cut and paste)

## Applicable for folders, as shown below 
# shutil.move(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\test', r'C:\Users\Yatish Nataraj\Downloads\Documents\test')

### 14.) Copy tree, ie copy a folder and the subfolders inside the main folder -> shutil.copytree function 


## To create a tree structured diectory (directories inside a directory)
# os.makedirs(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\test\test1\test2\test3')


# shutil.copytree(r'C:\Users\Yatish Nataraj\Desktop\Python Projects\test',r'C:\Users\Yatish Nataraj\Downloads\Documents\test')

### 15.) os.system function -> Just we can enter the commands, like commands on cmd prompt 

# os.system('calc')

## Mainly helpful for installation, example below

# os.system('pip3.14 install boto3')







