# Bigger than will be this: A > B
# Smaller than will be this: A < B
# Bigger than or equal to will be this: A >= B, the equal will come later
# Smaller than or equal to will be this: A <= B, the equal will come later
# Equal to will be this: A == B
# != > not equals

# = vs ==
# = is used for assignment, while == is used for comparison. 
# For example, A = 10 assigns the value of 10 to A
# While A == B checks if A and B are equal.

print(12 > 11)
print(11 >= 11)

# if condition
age = 19

if age >= 18:
    print("You can vote.")

name = "John"
if name == "John":
    print("This person has been missing.")

a = 101
if a > 100:
    print("It is greater than 100.")

b = -1
if b < 0:
    print("It is a negative number.")

print(3 % 2)
print(5 % 2)
print(57 % 2)
print(8 % 6)
# remainders with any number, x - 1 = biggest remainder
# usually, always divided by 2
# Even % 2 == 0
# Odd % 2 == 1
# whatever number is divided by 2, the remainder will be either 0 or 1.
# if the Remainder is 0, then it is divisible by that number it was divided by, and if the Remainder is 1, then it is not divisible by that number it was divided by
# focus is on the remainder as usual, not quotient, because the remainder.

z = 9
if z % 2 == 0:
    print("Even number.")
else: 
    print("Odd number.")

if age < 18:
    print("You are not able to vote right now.")
else: 
    print("You are able to vote.")

# and , or

# and = both conditions must be true
nationality = "Malaysian"
if nationality == "Malaysian" and age >= 18:
    print("You can vote in Malaysia.")
# or = either one of the conditions must be true
major = "Psychology"
graduate = True
if major == "Psychology" or graduate == True:
    print("You can code with us.")

# Exercises

# 1
number = 10
if number % 2 == 0:
    print(number * 5)
else :
    print(number + 5)
#2
number2 = 15
if number2 % 3 == 0:
    print(number2 * number2)
else: 
    print(number2 * number2 * number2)

#3
number3 = 9
if number3 % 5 == 0:
    print(number3 / 2)
else: 
    print(number3 * 2)

#4
number4 = 28
if number4 % 2 == 0 and number4 % 3 == 0:
    print("Special Number.")
else: 
    print(number4 % 2)

#5
number5 = 2 + 2
if number5 == 4:
    print(number5 / 2)
else:
    print(number5 * 2)

#6
number6 = 11
if number6 % 10 == 0:
    print(number6 - 10)
else:
    print(number6 + 10)

#7
number7 = 12
if number7 % 6 == 0:
    print(number7)
else:
    print(number7 * number7)

#8
number8 = 2 * 3
if number8 % 5 == 0:
    print("Multiple of 5.")
else:
    print(number8 + 1)

#9 
number9 = 22
if number9 % 7 == 0:
    print(number9 / 7)
else:
    print(number9 % 7)

#10
number10= number + number2 + number3
if number10 % 3 == 0:
    print(number10 / 3)
else:
    print(number10 * 3)

#11
number11 = 24
if number11 % 4 == 0 and number11 % 6 == 0:
    print("Divisible by 12.")
else:
    print("Not divisible by 12.")

#12
number12 = 18
if number12 % 9 == 0:
    print(number12 - 9)
else:
    print(number12 + 9)