# Day11 class on December 22nd

print ("Welcome to Day 11 class")

# Lists, tupple and dictionary functions - Part2

########## Deletion of arguments/values in a variable

##### L and D supports, this as these are mutable but is not supported in T since it is immutable

################ Deletion in Lists ##############################

###### Deletes the value -> Based on the Index (result is not stored), deletes and stores the result(result is stored), delets the element based on the entered value (Directly deletes the value, not based on the position) & Deletes the entire arguments/values


## Deletes based on the Index, but the result is not stored enywhere

# L = [10,20,30,40,50]

# del L[0]
# del L[-1]
# del L[1:3]
# print(L)

# print (L[::-2])
# del L[::-2]
# print (L)

## Deleting the value based on the index/keyword in Dictionary

# D = {'E':10, 'F':20, 'J':30, 'H':40, 'I':50}

# del D['F']
# print (D)

# For Example -

# D = ['A','', 'B','', 'C', '']

# print (D[1::2])
# del D[1::2]
# print(D)

## pop function -> Deleting and storing the index value in List -

# L = [10,20,30,40,50]
# res = L.pop(1)
# print(L)

# L.insert(1,res)
# print(L)

## Remove function in a list -> Directly removes the value 

# L = [10,20,30,40,50]

# L.remove(20)
# L.remove(30)
# print(L)

##### Only the 1st occuranace is deleted

# L = [10,20,50,30,40,50]
# L.remove(50)
# print(L)

## Clear function in a list -> Clears all the values in a list

# L = [10,20,30,40,50]

# L.clear()
# print(L)

## Clear function in a Dictionary -> Clears all the values in a Dictionary

# D = {'A':10, 'B':20, 'C':30}

# D.clear()
# print(D)

########## Other functions in L, T & D 

## Count function -> Applicable for Lists and tupple, not applicable for Dictionary
#If no matching elements, to count then the value will be result will be 0.

# L = [10,20,30,40,50,60,10,20,10,10]
# res=L.count(20)
# print(res)

# T = (10,20,30,40,50,60,10,20,10,10)
# res1=T.count(19)
# print(res1)

## Update function (Overwrites)-> Applicable for Lists and Tupples, not applicable for Dictionary

# L[0] = 10, which is overwritten as L[0]=9.66.  Overwritting is applicable for both Lists and Tupples

# L = [10,20,30,40,50]
# L[0]= 9.66
# print(L)

# Dic = {'A':10, 'B':20, 'C':30, 'D':40, 'E':50}
# Dic['D']=100 
# print(Dic)

## Index function -> Is Applicable for Lists and Tupples, where Index function finds the position of element

# L = ["Yatish" ,"Bangalore", "India", 100, 200, 10000]
# res=L.index(200)
# print(res)

# T = ("Yatish" ,"Bangalore", "India", 100, 200, 10000)
# res1=T.index("India")
# print(res1)

## Sort Function -> Applicable only for List.
## There are 2 sort functions -> sorting in acsending order and the other is sorting in descending/reverse order 

# Acsending order -> sort()

## Sorting in descending/reverse order -> reverse() -> Given list of elements are reversed
# L=[5000, 20, 4000, 100, 200, 10000]
# L.reverse()
# print(L)

### sort() and reverse() functions are applicable for string arguments 

# L =["Yatish", "Banagalore", "India"]
# L.sort()
# print(L)

# L.reverse()
# print(L)

## Copy function -> Used only for Lists

## Types of copy -> Shallow copy & Deep copy

# id function -> Address of the variables 

#################### Shallow copy 

# L1 = ["Yatish", "Banagalore", "India"]

## Shallow Copy
# L2 = L1 

# print (L1)
# print (L2)

## As verfied, from the shallow copy, the varibles L1=L2. But in shallow copy, the address of the variables are different.

## Printing the id of L1 and L2, L2 = L1 (Shallow copy, the id's of L1 and L2 are the same )
# print (id(L1))
# print (id(L2))

#### In future, if I need to make any changes in L1 or L2, the changes will be reflecting on both L1 and L2, since the address (memory location) of both L1 and L2 are the same 

########################## Deep copy

# L1 = ["Yatish", "Banagalore", "India"]

## Deep Copy
# L2 = L1.copy()

# print (L1)
# print (L2)

## Checking the addresses of L1 and L2 (i.e L2 = L1.copy()). To check if the addresses of L1 and L2 are matching, in case of Deep copy

# print(id(L1))
# print(id(L2))

## After verification of addresses for L1 and L2. we can conclude that, in deep copy, the addresses are different


### In future, if I need to make any changes in L1 or L2, the changes will be mot be reflecting on the copied variab;e, since the address (memory location) of both L1 and L2 are the different 


####### conersions functions -> Applicable for only Lists and Tupples 


######################## Lists to Tupple 
# L = ["Yatish", "Banagalore", "India"]

## List
# print(L)
# print(type(L))

## List to tupple
# T = tuple(L)
# print (T)
# print(type(T))

######################## Tupple to lists

# T = ("Yatish", "Banagalore", "India")

## Tupple 
# print (T)
# print (type(T))

## Tuple to list
# L = list(T)
# print(L)
# print(type(L))

############# set functions -> Applicable for lists

## set functions are used to remove the duplicate values in a given list

# L = [1,2,1,1,1,2,3,4,3,3,3,3,4,5,5,5,5,4,4,4,4]

# unique_list = list(set(L))
# print (unique_list)

# L = ["Yatish", "Banagalore", "India", "Yatish", "Banagalore", "India", 4 ,5 ,4,4,4,4,5,5,5,6,7,7,7,7]

# unique_list = list(set(L))
# print(unique_list)


################# Dictionary functions  -> Used only for dictionaries 

# D = {'A':10, 'B':20, 'C':30, 'D':40, 'E':50}

## List only the keys ( Output is displayed in list format) -> i.e extracts the key seperatly and converts to a list format
# ######## key = list(D.keys())
# print(key)

## List the values ( Output is displayed in list format) -> i.e extracts the values seperatley and converts to a list format
# ########### Key_values = list(D.values())
# print(Key_values)

## Items will give tupple of list -> each 'key': value pair is displayed in tupple format and the multiple tupples of 'key': value pair are displayed in lists and then further encloded within the tupple 

# result = D.items()
# print (result)

###### Example and use case of items 


# x = {'A':10, 'B':20, 'C':30, 'D':40, 'E':50}

# This prints only key
# for a in x:
#     print(a)

# To print key and the corresponding values -> Displays in Tupple format
# for b in x.items():
#     print(b)    

# for c,d in x.items():
#     print(c,d)    

############## get function -> Applicable only for dictionary 

# D = {'A':10, 'B':20, 'C':30, 'D':40, 'E':50}

# To print the index/key and it's value
# print(D['A'])

# Now if I print, below we get error. Since X is not present in the dictionary
# print(D['X'])

# In order to avoid the above error, we use get function

# res = D.get('X',999)
# print(D['A'])

# Now we don't get error, as we are printing X via res, X is set to a default value 999
# print(res)

