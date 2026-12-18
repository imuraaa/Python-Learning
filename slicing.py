# Slicing 
# a[start: stop: step], its like a range function but shorter

a = [0,1,2,3,4,5,6,7,8,9,10]
print(a[2:7])
print(a[1:8:2])
print(a[3])

b = a[::-1] # reversing a list (they become the default value when it has -1 as a step)
# b = a[-1: -len(a)-1: -1] same thing
print(b)

# Negative Indexing
print(a[-1::]) 
c = [1,2,3,4,5,6,7,8,9] 
print(c[-1:-4:-1])

# Exercise
d = [1,2,3,4,5,6,7,8,9]
print("Exercise Starts Here")
# return the last two elements of the list (return means produce/output)
print(d[-2:])
# return all the elements except the last three
print(d[:-3:])
# return the elements from the fourth last element up-to but not including the last element
print(d[-4:-1:1])
# return every second element from the 2nd item to the last 2nd item
print(d[-8:-1:2])