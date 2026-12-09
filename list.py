# how to create lists

a = [1, 2, 3, 4]
print(a) # how to print a list
a = list((1, 2, 3, 4))
print(a)

# how to create an empty list

a = []
print(a) # how to print an empty list

# how to check the type of a list
print(type(a))

a = [1, 1, 1, 1]
print(a)

# length = n - 1 where n is the length of the list
# index starts from 0 ends at n-1 where n is the length of the list
print(len(a)) # how to check the length of a list = len(name of list variable)
# e.g length - 5 , indexes - 0, 1, 2, 3, 4
a = [1, 2, 3, 4] 
print(a[0]) # how to access the first element of a list
print(a[1])
print(a[5]) # this will give an error because the index is out of range