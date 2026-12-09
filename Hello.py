print("Hello World!") 
print("12")

# Calculations
print(1 + 1)
print(10 - 2)
print(2 * 3)
print(12 / 6) # output will be a decimal value
print(13 % 5) # Remainder operation

# Data Types
# 1, 2, 3 ... (whole numbers) they are called Integer(s)
# -1.1, 2.4 ... (decimals/fractional values) > Decimal values, Decimal point numbers, Floating point numbers
print(type(2))
print(type(2.2))
# Anything thats related to language, names, etc > Strings
print(type("hello")) # quotation marks > string
print(1)
print("1")
print('1')
print(type(1))
print(type("1"))
print(type('1'))
# True, False (statements) > Boolean(s)
print(True)
print(False)
print(type(True))

# Variables = a way to store something
# make a variable
# create a variable
# declare a variable
# initialize a variable
num = 10
intnum = 1
floatnum = 1.1
stringvar = "1"
bool = False

print(intnum)
print(floatnum)
print(stringvar)
print(bool)
print(intnum, floatnum, stringvar, bool)
a = 123456
# Rules of naming variables
# no spaces between the names
# the first letter of a word will be in Uppercase, except for the first one (intNum = 10) (aVeryBigNum = 12313421) > its called a Camel Case
# Snake case = underscores (int_num = 10)
# keywords/reserved keywords = we shouldn't use keywords as variables

a = 12
b = 13
a = 10
# the last/most previous variables count
print(a)
print (a + b)
c = a + b
print (c)

# adding integers
print(a, b) # 10 13
print(a + b) # 23
# adding strings
print("12", "13") # 12 13
print("12" + "13") # 1213

# concatenation (+)

print("I am Jacob")
print("I am playing games")
print("I am Jacob,", "I love playing games.") # to print in the same line, just use ","
print(a, b, c)
print("I am Jacob," + "I love playing games.") # using + will not give space, commas give space by default

# string
g = "go"
e = "" # empty string
w = "   " # a space = whitespace
print(e)
print(w)

test = "          test    " # leading whitespaces and trailing whitespaces

name = "Jerry"
age = 20
print("My name is Jacob")
print("My name is", name)
print("My name is"+ name)
print("My name is"+ " Jerry")
print("My name is"+ " " + "Jerry")
#print("My name is"+ " " + name + "." + " " + "I am" + age + "years old" + ".")
# the + sign is only able to add variables or values of the same data type.
print("My name is"+ " " + name + "." + " " + "I am" , str(age) , "years old" + ".")
# temporarily changing the type by using str(var), int(var), etc > temporary conversion
R = 12
print(str(R) + "RM")
print(R, "RM") # example of not needing to use "," but "," allows u to not do temporary conversions
S = 50
print (str(S) + "RM")
print (S, "RM") 
print (str(S) + "RM" , str(R) + "RM")
print ("RM" + str(S) , "RM" + str(R)) 
print ("RM", S + R) 
print(type("RM"))
print (type(S), type(R))
print ("RM" + "", S + R)