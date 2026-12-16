# given a list of numbers, print if the index is odd or even and if the item is odd or even

a = [1,2,3,4,5,6]
for index in range(len(a)):
    print(a[index], index)
    if index % 2 == 0:
        print("Even")
    else:
        print("Odd")
    if a[index] % 2 == 0:
        print("Even")
    else:
        print("Odd")

# given a list of a variable, print if the variable exists in the list w/o using IN operator, must use a for loop

b = [10,22,45,91,100]
num = 22

for i in range(len(b)):
    if b[i] == num:
        print("It exists in the list")
    else:
        print("Not found in the list")

# given a list of integers print the double of the elements

c = [2,6,9,13,37,98]

for item in c:
    print(item * 2)

# given a list of numbers, convert each of the numbers to its double

d = [12, 23, 56, 89]

for index in range(len(d)):
    d[index] = d[index] * 2
print(d)

# given a list of integers, print from the second index all the way to the end. The size of the list should be a min of 4
e = [1,2,3,4,5,6]

for index in range(2, len(e)):
    print(e[index])

# given a list of numbers, print the elements backwards

f = [2,5,8,10]

for index in range(len(f)- 1, -1, -1):
    print(f[index])

# [44, 7, 8, 1 ,3, 9, 6, 2, 4, 10] = output is 10 6 1 44

g = [44, 7, 8, 1 ,3, 9, 6, 2, 4, 10]

for index in range(len(g)- 1, -1, -1):
    print(g[index])
for index in range(len(g) - 1, -1, -3):
    print(g[index])

# given a list of numbers print from the 2nd last item of the list backwards

h = [1,2,3,4,5]

for index in range(len(h) -2, -1,-1):
    print(h[index])

# [1,2,33,44,55,6,7,8], given this list, print True/False for ea of the items
# if the vallues falls within the range of the index for the list

i = [1,2,33,44,55,6,7,8]

for item in i:
    if item >= 0 and item<= len(i) - 1:
        print("True")
    else:
        print("False")

# given a list, print the values that are divisible by 3

j = [1,9,2,6,5,7]

for item in j:
    if item % 3 == 0:
        print(item)

# given a list of integers and variable,print only the items that are divisible by the variable

k = [23,11,22,45,55,100]
num = 5

for item in k:
    if item % 5 == 0:
        print(item)

# given a list of numbers, print if they are odd or even

l = [1,3,5,4,6,12]

for item in l:
    if item % 2 == 0:
        print("Even")
    elif item % 2 != 0:
        print("Odd")

# given a list of numbers, only print the first even number of the list

m = [712, 22, 9, 85, 88]

for item in m:
    if item % 2 == 0:
        print(item) 
        # paused 



# -ve index
z = [1,2,3,4,5]

for index in range(-1, -len(z)-1, -1):
    print(z[index])
# negative indexes
# 0 1 2 = -3 -2 -1
# 0 1 2 3 4 = -5 -4 -3 -2 -1

# think first, visulize/think twice, then code