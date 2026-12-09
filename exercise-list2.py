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