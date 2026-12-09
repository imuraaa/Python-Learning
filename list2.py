a = [] # empty list
a = [1,2,3,4,5] # list with pre-filled data
# lists can contain diff data 
a = [1.1,2.2,3.3]
a = [True, False, True, True]
a = ["One", "Two", "Three" , "Four"]
# python can mix diff data types
a = [1, True, 56.43, "Zero"] # 0 1 2 3 (called index)
print(a)

# how to access specific indexes in a list
print(a[0])
print(a[1])
print(a[2])
print(a[3])
# -ve indexes, count lists backwards
print(a[-1])
print(a[-2])
print(a[-3])
print(a[-4])
# +ve index ends with n - 1
# -ve index ends with -n

# length of a list
print(len(a))

# type of list
print(type(a))

# how to know if an item is in the list
a = ["One", "Two", "Three" , "Four"]
if "Three" in a:
    print("The item is in the list.")
else:
    print("Item not found.")

# how to change item value in a list
a = [1, True, 56.43, "Zero"]
a[1] = 2
print(a)

# how to add items to a list -> .append()
b = [2,4]
b.append(5) # -> adds an item at the end of the list (this case 5)
print(b)

# how to add items in a specific index in a list -> .insert()
b.insert(1, 55) 
print(b)

# practice 1 -> adding items at the start and end of the list without mentioning the length (hard coded value)
c = [1,2,3,4] # 0-3 index
c.insert(0, 7), c.insert(len(c), 9)
print(c)

# merging two lists -> .extend()
d = [1,2,3]
e = [3,5,6]
d.extend(e)
print(d)

# removing items from a list -> .remove()
d.remove(5)
print(d)

# .pop() -> removes items at the end of the list by default
d.pop()
print(d)
d.append(11)
d.append(22)
d.append(33)
print(d)
d.pop(1) # insert value in .pop to remove a specific index
print(d)

# remove the last item without hardcoded value .pop()
z = [10,20,30,40,50]
z.pop(len(z) - 1) # final index is n - 1 (n is length)
print(z)

# how to delete an item -> del
del d[1]
print(d)

# del d
# print(d)

# how to clear a list into an empty list
d.clear()
print(d)

# loop in a list
# through the items (specific values) or through the index (specific position in the list)

fruit = ["apple", "banana", "mango"]

# looping through items
# code wont deal with indexes
for item in fruit:
    print(item)

# looping through index
for index in range(len(fruit)):
    print(fruit[index])

# declare a list, all integers (1-4), print the items but the result is 2-5, do not change the value of the items
f = [1,2,3,4]
for ind in range(len(f)):
    print(f[ind] + 1)

# print the index and the value at the same time in the list
g = [1, 2 ,3 ,4]
for ind in range(len(g)):
    print(f[ind], ind)

# print 22 and 49 only and 11 and 35
f = [11, 22, 35, 49]
for i in range(0, len(f), 2):
    print(f[i])
for i in range(1, len(f), 2):
    print(f[i])