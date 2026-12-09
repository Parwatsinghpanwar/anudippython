
# a=[8,2,6,3,5,7,8,4,6,2]
# max_value=a[0]
# mid_valu=max_value<a[1]
# for i in a:
#     if i<mid_valu:
#         mid_valu=i
        

# print(mid_valu)


# sort_a=sorted(a)
# dub=set(sort_a)
# sor_b=list(dub)

# print(sor_b[-4:])
# for i in range(1,110):
#      print(i)

# a=[1,4,5,6,6,7,8,89,90,5,3,2,1,1,1,1]
# ans=len(a)
# print(ans)

# a=[5,6,8,4,8,6,8,9,4,8]
# b=set(a)
# print(b)

# a=[5,6,8,4,8,6,8,9,4,8]  #.........2k
# print(type(list(set(a))))


# c=['shobit']
# print(type(c))

# a = ['yug']
# b =''.join(a)
# print(b,type(b))

# Shobit Sharma

# LIST:
# A list is an ordered, mutable (changeable) collection of items written inside square brackets. Items can be of different data types and duplicates are allowed.
# •	Ordered: items keep the position in which they were added.
# •	Mutable: we can add, remove and change items after creation.
# •	Indexed: the first item has index 0, the last has index -1.
# •	Allows duplicates and mixed types.



# SET:
# A set is an unordered collection of unique items written inside curly braces. It is based on a hash table, so checking membership (x in s) is very fast.
# •	Unordered: no index, so s[0] is not allowed.
# •	Unique: duplicates are removed automatically.
# •	Items must be immutable (numbers, strings, tuples). A list cannot be placed inside a set.
# •	The set itself is mutable: we can add and remove items.


# c={}
# # print(type(c))
# a=[]
# print(type(a))   #list

# b=()
# print(type(b))  #tuple



# a=[8,2,6,3,5,7,8,4,6,2]

# print(a.pop(2))
# a=(list(set(a)))
# a=a.remove(3)
# print(a)

# b=(1,3,5,7)
# a=a+b(4,6)
# print(a)


# Shobit Sharma

# A tuple is an ordered, immutable collection written inside round brackets. Once created, its items cannot be changed, added or removed.
# •	Ordered and indexed like a list.
# •	Immutable: safer for data that should not change (days of week, coordinates, settings).
# •	Faster and uses less memory than a list.
# •	Can be used as a dictionary key or set item (lists cannot).
# High security

# We can use tuple as a key in dict
# b=(1,3,5,7,'sghjgg')
# c={b:23}
# print(c)

# a=[1,2,3,4,5]
# sum=0
# # sum of all elements
# for i in a:
#     sum=sum+i
# print(sum)

# a='shobit     sharma'

# set1 = {1, 2, 3}

# set2 = {3, 4, 5}

# print(set1.intersection(set2))

# my_tuple = (1, 2, 3)

# print(my_tuple[0])


# my_tuple = (1, 2, 3, 1, 2, 3,2)

# print(my_tuple.count(2))

# set1 = {1, 2, 3}

# set2 = {3, 4, 5}

# print(set1.union(set2))


# my_dict = {'a': 1, 'b': 2, 'c': 3}

# print(my_dict['b'])
# number = 0
#  while number <= 10:
#      print("Number: ", number)

#      number = number + 1


#  for i in range(4):

#   print("Hello world!")



# for i in [1,2,3,4,5]:
#     print(i)



# for i in range(5,1,-1):
#     print(i)

# x = "abcd"
# for i in range(len(x)):
#    print(i)

# number = 5
# while number <= 5:
#     if number < 5:
#     number = number + 1
# print(number)

#  for i in range(0,2,-1):
#     print(i)


#01/12/26 class string 

# what is string set of charatar 

# data=''' parwat singh
#              panwar '''

# print(data)

# Name= "parwat singh"
# print(Name[1])
# print(Name[-1])
# print(Name[1:5])



# python
# text = "python"

# # 1. String ko list mein convert karein
# chars = list(text)
# n = len(chars)

# # 2. Nested loop se characters ko compare aur swap karein
# for i in range(n):
#     for j in range(0, n - i - 1):
#         # Descending order (Z-A) ke liye '>' ki jagah '<' lagayein
#         if chars[j] > chars[j + 1]:
#             # Characters ko swap karein
#             chars[j], chars[j + 1] = chars[j + 1], chars[j]

# # 3. List ko wapas string mein jodein
# sorted_text = ""
# for char in chars:
#     sorted_text += char

# print(sorted_text)


# name="ha"
# print(name*4)

 
# data="pArwat"
# print(data1==data)
# print(data1>data)
# print(data1<=data)
# count=0

# for i in data1:
#     count+=1
    
# print(count)
# data="parwat singh"

# ans=data.strip()
# print(ans)

# data1 = "madan"
# reverse_str = ""

# # Loop se string ko ulta (reverse) karein
# for i in data1:
#     reverse_str = i + reverse_str

# # Original aur reverse string ko compare karein
# if data1 == reverse_str:
#     print("Palindrome hai")
# else:
#     print("Palindrome nahi hai")

# data1 = "madam"
# if data1 == data1[::-1]:
#     print("Palindrome hai")
# else:
#     print("Palindrome nahi hai")

# data="name"
# for i for data:
    
# data1 = "hello world"
# vowels = "aeiouAEIOU"
# count = 0

# for i in data1:
#     if i in vowels:
#         count += 1

# print("Total vowels:", count)


# data1 = "hello world"
# count = 0

# for i in data1:
#     # Har ek vowel ko 'if' aur 'or' se check karein
#     if (i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u' or
#         i == 'A' or i == 'E' or i == 'I' or i == 'O' or i == 'U'):
#         count += 1

# print("Total vowels:", count)

# for i in range(5):
    
#     for j in range(i,0,-1):
#         print(j,end=" ")
        
#     print() 
   
# for i in range(5,1,-1):
#     for j in range(i,0,-1):
#         print(j,end=" ")
#     print() 


