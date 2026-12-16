# .append
a = []
a.append(1)
a.append(2)
a.append(2)
a.append(3)
a.append("1")
a.append("True")
a.append(11.654)
a.append([1,2,3])
print(a)

#a.clear() # to remove items

b = a # better way
b = a.copy()

print(b)

# .count
print(a.count(2)) # to find how many times the item pops up in the list
print(a.count(11))

# merging lists = .extend
aa = [1,2,3] # 3kb taken, after extend its 6kb
bb = [2,3,4] # 3kb
cc = aa + bb #6kb taken
# therefore .extend takes less space
aa.extend(bb)
print(aa, bb)

# .tuple
t = (1,2,4)
bb.extend(t)
print(bb)

#.index() = find the index of the item in a list
fruits = ["apple", "banana", "mango", "banana", "apple", "guava"]
index = fruits.index("banana") # we will only get the first index
print(index)
# what if we wanna narrow the search space?
# we know the first index where we want to start from
start_index = fruits.index("banana", 2)
print(start_index)
# start, end
start_end_index = fruits.index("apple", 2, 5)
print(start_end_index)

# .insert (index, item) = to add items at a specific position in a list
fruits.insert(3,"cherry")
print(fruits)

# .pop() = removes item in the end, .pop(index number), removes the specific item in the index

# .reverse = reverse a list
fruits.reverse()
print(fruits)

# .sort() = sorting a list
d = [2,66,8,2,0]
d.sort() # ascending order
print(d)
d.sort(reverse=True) 
print(d)

char = ["z", "a", "x", "b", "y", "m"] # every character has a value 
char.sort() # sorted by ASCII value, each character has a value, incremental
print(char)

names = ["djohn", "dsparrow", "ddavid"] # it will take the first letter, then the second letter
names.sort()
print(names)

# x = [1,4,6,7,2,9,4]
# loop through the list and put the even values in a new list
x = [1,4,6,7,2,9,4]
xx = []
for items in x:
    if items %2 == 0:
        xx.append(items)
print(xx)

# y = [1,2,3,4,5,6,7]
# z = [2,4,6,8,10]
# remove the items of z from list y
y = [1,2,3,4,5,6,7] # = 1,3,5,7
z = [2,4,6,8,10]

for item in y:
    if item == item in z:
        y.remove(item)
print(y)

# solution
# for item in z:
#   if item in y:
#       y.remove(item)

# for item in y:
#   if item in z:
#       y.remove(item)

# p = [3,4,5,6,7]
# q = [0,1,2,3,4]
# if an item of q dosent exist in p, add them to p
p = [3,4,5,6,7] # = 3,4,5,6,7,0,1,2
q = [0,1,2,3,4]

#for item in q:
#    if item in p:
#        q.remove(item)
#p.extend(q)
#print(q)

# solution
for item in q:
   if item not in p:
       p.extend([item]) # anything in [] becomes a list
print(p)

# g = [1,2,3,4,5]
# h = []
# put the items of g into h in reversed order without using reverse()

g = [1,2,3,4,5] # 0,1,2,3,4 = -5,-4,-3,-2,-1
h = []

for item in g:
    if item not in h:
        h.extend([item])
for index in range(-1, -len(h)-1, -1):
    print(h[index])
