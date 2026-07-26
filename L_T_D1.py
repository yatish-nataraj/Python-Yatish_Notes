# Day10 class on December 15th

print ("Welcome to Day 10 class")

# Lists, tupple and dictionary - Part1

# L,T,D are collection variables, Collection Variables are the variables, which can hold multiple variables (scalar variable -> Has only 1 variable)

# Lists = [,] -> Changable/mutable (Like -> Text file)
# Tupple = (,) -> Unchangeable/immutable (Like -pdf file)
# Dictionary = {'Key' : value, } -> Changable/mutable (Like -> json file)

############################# Index operator []-> Works on List, tupple and dictinoary

 # L1 = [10,20,30,40,50]
# # print index values
# print(L1[0])
# print(L1[1:3])
# print(L1[:5])
# print(L1[1:])
# print(L1[-2])
# print(L1[:-3])
# print(L1[1:-3])
# print(L1[-5:-2])
# print(L1[1::1])
# print(L1[1::2])
# print(L1[-2::1])
# print(L1[-4:-1:1])
# print(L1[-4:-1:2])
# print(L1[3::-1])
# print(L1[3:1:-1])
# print(L1[3:1:-2])
# print(L1[-1:-3:-1])
# print(L1[-1::-1])
# print(L1[-1:-3:-1])
# print(L1[-2::-2])
#  print(L1[-2:-4:-2])

# Tupple -> Similar to lists, but it is immutable

# L1 = (10,20,30,40,50)

# print(L1[0])
# print(L1[1:3])
# print(L1[:5])
# print(L1[1:])
# print(L1[-2])
# print(L1[:-3])
# print(L1[1:-3])
# print(L1[-5:-2])
# print(L1[1::1])
# print(L1[1::2])
# print(L1[-2::1])
# print(L1[-4:-1:1])
# print(L1[-4:-1:2])
# print(L1[3::-1])
# print(L1[3:1:-1])
# print(L1[3:1:-2])
# print(L1[-1:-3:-1])
# print(L1[-1::-1])
# print(L1[-1:-3:-1])
# print(L1[-2::-2])
# print(L1[-2:-4:-2])

# Dictinoary -> Contains in key:value combination: In Dictinoary, key is the index
 
# var = {'A':10, 'B':20, 'C':30, 'D':40, 'E':50}
# print(var['A'])
# print(var['B'])
# print(var['C'])
# print(var['D'])
# print(var['E'])

# cred = {'username':"Yatish", 'password':"yatish@123"}
# print(cred['username'])
# print(cred['password'])

########################################Operators##################################

#### Concatenation operator (+)-> only works for Lists and tupple -> order also matters

#### As we know that, tupple are immutable we cannot add/delete/modify any variable. we can concnotatenate, as we are add/delete/modify in a existing variable. Instead we are creating a new variable

# L1 = [10,20,30]
# L2 = [40,50]
# L3 = L2 + L1
# res =  L1 + L2

# print(L3,res)

# L4 = (10,20,30)
# L5 = (40,50)
# L6 = L4 + L5
# res1 = L5 + L4

# print(L6,res1)

#### Dulpication operator (*) -> Works on only Lists and Tupple 

# L = [10,20,30]
# res = 3*L
# print(res)

# T = (10,20,30)
# res1 = 3*T
# print(res1)


# ## Does not work here
# D = {'A':10,'B':20,'C':30}
# res2 = 3*D
# print(res2)

##############################Membership Operators (in, not in) -> Works on L,T and D

# L = ["Yatish","Nataraj"]
# var = "yatish" in L
# print(var)

# T = ("Bangalore", "NY", "Miami", "Illinos")
# var1 = "bangalore" not in T
# print(var1)

# Checks keys in Dictinoary, not values
# D = {'A':"Apple",'B':"Ball",'C':"cat"}
# var2 = "E" in D
# print(var2)

#################################LTD functions -> Len,min,max,type

## len -> number of attributes/variables in the L/T/D 

#L = ["aaaa","zbbb","ccc","dddd","eee"]
#T = ("aaaa","zbbb","ccc","dddd","eee")
# D = {'A':"aaaa", 'B':"zbbb", 'E': "ccc"}

# res = len(D)
# print(res)

# ## max -> Prints the max number, in case of numbers. In case of strings, checks for the first letter in each string/words and then prints that string/word which is having highest precedence.

# res1 = max(D)
# print(res1)

# ## min -> Similar to mx, but in this case prints the min 

# res2 = min(D)
# print(res2)

# ## type -> Prints wheather the given collection variable is L/T/D

# res3 = type(D)
# print(res3)

######### Note in case of Tupple -> Checks for the keyword and prints, min and max keyword's precedence. Does check the value.


#####################Addition functions (Not applicable for Lists, since it is immutable)

### Lists -> addition in lists -> append,extend & insert
# 
# append function -> Will add the variable at the last, the list variable

# A = [10,20,30,40,50]
# A.append(60)
# A.append(70)
# print(A)

# # extend function -> we can add muliple arguments in a variable i.e adds another list, with the existing list

# A.extend([80,90,100])
# print(A)

# # insert function -> Will add arguments, to the existing list at the specified index value
# # say I need to replace index 20 to 110

# A.insert(0,"Anything")
# print(A)

### Dictionary -> Addition in Dictionary -> setdefault,update

# B = {'A':1,'B':2,'C':3,'D':4,'E':5}

# # setdefault function -> Adding a single keyword, with the value (Existing value will not be overwritten, by using a new value over the existing keyword)

# # B.setdefault('F',10)
# # print(B)

# # update function -> To add multiple values, from another list. We can overwrite the existing keywords with another values

# C = {'E':0.5, 'A':110, 'G':120}
# B.update(C)
# print(B)

# C.update(B)
# print(C)
