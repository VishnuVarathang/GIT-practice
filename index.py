print("Odd numbers between 1 and 20:")

for number in range(1, 21):
    # If a number divided by 2 has a remainder of 1, it's odd
    if number % 2 != 0:
        print(number, end=" ")
