# if-else
# strictly two conditions

# if-elif-else
# positive numbers, negative numbers and zero

num = 3
if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")

# if-else ladder
# if ----
# elif ----
# elif ----
# else ---

# e.g. age based conditions
# 12 -> free ticket
# 22 -> discount
# 64 -> free lunch
age = 75
if age >= 64:
    print("Free lunch")
elif age >= 22:
    print("Discount")
elif age >= 12:
    print("Free ticket")
# the code will check the conditions from top to bottom and will stop at the first condition that is true. In this case, since age is 75, it will print "Free lunch" and not check the other conditions.

# e.g 2


# compound conditions
# when dealing with multiple conditions in one block
age1 = 17
nationality = "Malaysian"

if age1 >= 18 and nationality == "Malaysian":
    print("You can vote in Malaysia.")
elif age1 >= 18 and nationality != "Malaysian":
    print("You can vote but not here.")
elif age1 < 18 and nationality == "Malaysian":
    print("You are not old enough to vote in Malaysia.")
elif age1 < 18 and nationality != "Malaysian":
    print("You are not eligible to vote anywhere.")

# nested if-else
# if-else in an if-else
if age1 >= 18:
    print("age ok")
    if nationality == "Malaysian":
        print("You can vote in Malaysia.")
    else: 
        print("You can vote but not here.")
else:
    print("age not ok")
    if nationality == "Malaysian":
        print("You are not old enough to vote in Malaysia.")
    else:
        print("You are not eligible to vote anywhere.")

# practice
#1
number = 1
if number >= 1 and number <= 10:
    print("Between 1-10")
else:
    print("Not between 1-10")
#1.1
if number >= 18 and number <= 27:
    print("Between 18 and 27")
else:
    print("Not between 18 and 27.")
#1.2
if number > 13 and number < 22:
    print("Between 13 and 22")
else:
    print("Not between 13 and 22.")
   
#2
number2 = 12
if number2 >= 10 and number2 % 2 == 0:
    print("Number greater than 10 and an even number.")
else:
    print("Number is not greater than 10 and is an odd number.")

#3
number3 = 21
if number3 % 2 == 0 and number3 % 5 == 0:
    print("Number is divisible by 2 and 5.")
elif number3 % 2 == 0:
    print("Number is divisible by 2.")
elif number3 % 5 == 0:
    print("Number is divisible by 5.")
else:
    print("Number is not divisible by 2 or 5.")

#4
age3 = 20
category = "Teenager"
if age3 >= 13 and age3 <= 19:
    print("You are a teenager.")
elif age3 <= 12:
    print ("You are a child.")
else:
    print ("You are an adult.")

#5
number4 = 120
if number4 >= 10 and number4 <= 20:
    print("Between 10 and 20.")
else:
    print("Not between 10 and 20.")

#7
n = 0
if n >= 1 and n % 2 == 0:
    print("Positive Even")
elif n >= 1 and n % 2 != 0:
    print("Positive Odd")
else:
    print("Negative or Zero.")

#8
a = 1
b = 20
c = 2
if a == b and a == c and b == c:
    print("They are the same number.")
else:
    print("They are not the same number.")

# next class: match-case (way of writing if else)