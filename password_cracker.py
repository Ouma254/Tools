import time
"""
This is a bruteforce password cracker 
It utilizes use of time 
"""

# user is prompted to enter their password
while True:
    print("Welcome to password cracker!\n\t1. Crack Password\n\t0. Exit")
    userchoice = int(input("> "))
    if userchoice == 1:

        password = input("Enter the password: ")

        start = time.time()
        chars = 'abcdefghijklmnopqrstuvwxyz'
        guess = []
        for val in range(5):
            a = [i for i in chars]
            for y in range(val):
                a = [x + i for i in chars for x in a ]
            guess = guess + a
            if password in guess:
                break
        end = time.time()
        clock = str(end - start)


        print("Your password: " + password)
        print("Time taken is :" + clock)

    elif userchoice == 0:
        print("Bye!")
        break