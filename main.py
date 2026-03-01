number = int(input("Please input a 4digit number that is even amd does not end with 0: "))
if number < 0:
    print("That is not a 4digit number, too small")
elif number > 9999:
    print("That is not a 4digit number, too large")
elif number % 10 == 0:
    print("That end is 0")
elif number % 2 == 0:
    print("That is even thank you")
else:
    print("That is not even number")