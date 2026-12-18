#Q1
fruits = ["apple", "banana", "orange", "cherry"]
newList = []
# add those fruits to the new list which has got an "a" in it 
# hint: treat strings like an array

for items in fruits:
    if "a" in items:
        newList.append([items])
        print(newList)

# List Comprehension: another way - simplified way of writing 

b = [x for x in range(5)] # for x in range(5), x is the item of the new list
print(b)

fruits2 = [item for item in fruits] # for items in fruits: , item is the new item
print(fruits2)

c = ["hello" for x in range(5)]
print(c)

d = ["world" for item in fruits]
print(d)

# 0....10, < 5, print a list of 0-10 but only numbers that are less than 5
e = [x for x in range(11) if x < 5] # you can do if else in a list
print(e)

fruits = ["apple", "banana", "orange", "cherry"]
newList = []
# add those fruits to the new list which has got an "a" in it 
# hint: treat strings like an array

fruits3 = [item for item in fruits if "a" in item]
print(fruits3) # fruits3 = newList

#Q2 Add all the fruits in a new list but do not add apple
fruits = ["apple", "banana", "orange", "cherry"]
newList2 = []

newList2 = [item for item in fruits if item != "apple"]
print(newList2)

# list comprehension allows you to manipulate the items
# manipulate the values (this case to uppercase)
fruits4 = [item.upper() for item in fruits if "apple" != item]
print(fruits4)

#Q3
fruitsZ = ["apple", "banana", "blueberry", "cherry", "kiwi"]
newList3 = []
# put all the items in a new list but if its a banana, store it as orange

newList3 = [item if item != "banana" else "orange" for item in fruitsZ]
print(newList3)

# list comprehension format : [manipulation for the new list [first] (if any), items, condition, further condtions (if any, for filter values from the source)]

#Q4
f6 = [-1,2,-3,4,-5]
# put the negative items into a new list

newList4 = [item for item in f6 if item <0]
print(newList4)

#Q5
f6 = [-1,2,-3,4,-5]
# convert the -ve values to +ve

newList6 = [-item if item < 0 else item for item in f6]
print(newList6)

#Q6
# put the even items in a list

newList5 = [item for item in f6 if item % 2 == 0]
print(newList5)

#Q7
# put the even items in a list but the saves numbers should be squared
newList5 = [item * item for item in f6 if item % 2 == 0]
print(newList5)

#Q8 change 16 to 100
newList5 = [item*item if item*item != 16 else 100 for item in f6 if item % 2 == 0]
print(newList5)

# test - change banana to N/A
fruitsY = ["apple", "banana", "cherry", "orange", "kiwi"]
fruitsX = []

fruitX = [item if item != "banana" else "N/A" for item in fruitsY]
print(fruitX)