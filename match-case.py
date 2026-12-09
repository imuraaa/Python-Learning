# match-case is another way of writing if-else statements

from unittest import case

# basic example of match-case
a = 40

match a:
    case 10:
        print("it is 10")
    case 20:
        print("it is 20")
    case 30:
        print("it is 30")
    case 40:
        print("it is 40")
    case 50:
        print("it is 50")
    case _: # default case
        print("it is neither 10 nor 20")
# combining multiple cases in one case statement
match a:
    case 10 | 20 | 30 | 40 | 50:
        print("it is one of the valid values.")
    case _: # default case
            print("it is neither of the valid values.")

# comparison withing match-case
b = 0
c = 0

match (b, c):
    case(0, 0):
        print("at the center.")
    case(1, 1):
        print("positive direction.")
    case(-1, -1):
        print("negative direction.")
    case _:
        print("none.")
# more efficient way of writing the above code
match (b, c):
    case(0, 0):
        print("at the center.")
    case (b, c) if a > 0 and b > 0:
        print("positive direction.")
    case (b, c) if a < 0 and b < 0:
        print("negative direction.")
    case _:
        print("invalid value.")

# example 1
month = 5
day = 4

match day:
    case 1 | 2 | 3 | 4 | 5 if month == 4:
        print("Weekday in April.")
    case 1 | 2 | 3 | 4 | 5 if month == 5:
        print("Weekday in May.")
    case _:
        print("No value.")

# nested match-case
age = 5
nationality = "abc"

match age:
    case age if age >= 18:
        match nationality:
            case "Malaysian":
                print("You can vote in Malaysia.")
            case _:
                print("You are not allowed to vote in Malaysia.")
    case _:
        match nationality:
                    case "Malaysian":
                        print("You cannot vote in Malaysia yet.")
                    case _:
                        print("You are not allowed to vote anywhere yet.")

# exercises
# 1

number = 0

match number:
    case number if number > 0:
        print("Positive number.")
    case number if number < 0:
        print("Negative number.")
    case _:
        print("Zero.")

#2

number2 = 24

match number2:
    case number2 if number2 >= 2 and number2 <= 22:
        print("Small")
    case number2 if number2 >= 25 and number2 <= 55:
        print("Big")
    case _:
        print("Invalid")

# 3

score = 49
bonus = 50

match score:
    case score if score + bonus >= 100:
        print("Master Player")
    case score if score + bonus >= 70 and 99:
        print("Pro Player")
    case _:
        print("Beginner Player")

# 4

username = "admin1"
password = "python1234"

match (username, password):
    case("admin", "python123"):
        print("Login Successful")
    case("admin", _):
        print("Wrong Password")
    case _:
        print("Unknown User")
# nested match-case 
match username:
    case "admin":
        match password:
            case "python123":
                print("Login Successful")
            case _:
                print("Wrong Password")
    case _:
        print("Unknown User")

# nesteds are better than using multiple match-case statements because it is more efficient and easier to read.
# usually nesteds are used when there are multiple conditions to check for a single variable.

# 5

x = 5
y = 5

match x:
    case x if x > 0 or x < 0:
        match y:
            case y if y > 0:
                print("Positive Coordinate")
            case y if y < 0:
                print("Negative Coordinate")
            case y if y == 0:
                print("On X-axis")
    case x if x == 0:
        match y:
            case y if y > 0 or y < 0:
                print("On Y-axis")   
# cleaner way of writing the above code is to use a single match-case statement with multiple conditions.
match (x, y):
    case (x, y) if x > 0 and y > 0:
        print("Positive Coordinate")
    case (x, y) if x < 0 and y < 0:
        print("Negative Coordinate")
    case (x, _):
        print("On X-axis")
    case (_, y):
        print("On Y-axis")