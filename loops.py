# loop = repeating a task over and over again until a certain condition is met
# for loop

# we want to print 5, 5 times
for _ in range(5):
    print(5)
# this range specifies how many times the task will be repeated

#print Hello 3 times
for _ in range(3):
    print("Hello")

# print hello and world in seperate 3 times
for _ in range(3):
    print("Hello")
    print("World!")

# why are we using _ in the for loop? because we are not using the variable in the loop, so we can use _ to indicate that we are not using it.
# there was no need for a count/counter of the number of times the loop has run, so we can use _ to indicate that we are not using it.
# if we need a count of the number of the task, an i or any other variable is needed to be used in the for loop.

# printing from 1 to 5
for j in range(5):
    print(j + 1, j)

# print from 1 to 15
for i in range(15):
    print(i + 1)

# print from 5 to 15
for e in range(11):
    print(e + 5)
for i in range(5, 16):
    print(i)

# step value = the value by which the loop will increment or decrement the variable in the loop.
for i in range(5, 26, 5):
    print(i)

# range(_) # end value, when there is no start value, the start value will be 0. 
# range(_, _) # first value will be the start value and second value will be the end value. The end value will end at -1
# range(_, _, _) # first value will be the start value, second value will be the end value and third value will be the step value

# if something has () it is a function. () "Paranthesis".
# value in the paranthesis is called parameter. (a) = 1 parameter, (a, b) = 2 parameters, (a, b, c) = 3 parameters.
# it can take up to 3 parameters, start, stop, step.

# print from 2 to 22 with 2 steps at a time
for i in range(2, 23, 2):
    print(i)
# print all the even numbers from 1 to 33
for i in range(1, 34, 2):
    print(i + 1)
# print all the odd numbers from 0 to 18
for i in range(1, 19, 2):
    print(i + 1)

# variable reassignment in the for loop
a = 10
a = 5
b = 1
ab = 5

a = a + 5
ab += 5 # short version of a = a + 5

a = a - 5
ab -= 5 # short version of a = a - 5

a = a * 5
ab *= 5 # short version of a = a * 5

a = a / 5
ab /= 5 # short version of a = a / 5

a % 5 
ab %= 5 # short version of a = a % 5

for i in range(5, 26, 5):
    # print(i)
    pass # pass is used to indicate that the loop will do nothing, it will just pass and continue to the next iteration of the loop.

# print 0 to -5
print("Here")
for i in range(0, -6, -1):
    print(i)

# print -1 to -7
for i in range(-1, -8, -1):
    print(i)

# print 2 to -2
for i in range(2, -3, -1):
    print(i)

# print all the -ve odd numbers from 0 to -14
for i in range(-1, -15, -2):
    print(i)
# print all the -ve even numbers from -1 to -17
for i in range(-2, -17, -2):
    print(i)

# combining for loop and var reassignment
sum = 0
for i in range(1, 11):
    sum = sum + i
print(sum)

# print the sum of all the even numbers from 0 to 15
sum1 = 0
for i in range(0, 15, 2):
    sum1 = sum1 + i
print(sum1)
print(2 + 4 + 6 + 8 + 10 + 12 + 14)
# print the sum of all the odd numbers from 0 to 15
sum2 = 0
for i in range(1 , 16, 2):
    sum2 = sum2 + i
print (sum2)
print(1 + 3 + 5 + 7 + 9 + 11 + 13 + 15)
# print their difference
print(sum1 - sum2)

evenSum = 0
oddSum = 0
for i in range(0, 16):
    if i % 2 == 0:
        evenSum += i
    else:
        oddSum += i
print(evenSum - oddSum)

# 6 1.......6 multiplied to 6
n = 5
mNum = 1
# 120
for i in range(1, 6):
    mNum = mNum * i
print(mNum)