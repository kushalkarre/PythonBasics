# 15_ExitLoop.py
# Description: When user enters Quit, the loop will exit. You will see the input is positive or negetive
# Author: Kushal Karre
# Date: 2026-12-16


print("Enter a number  to check if it is positive or negative. \n Enter \"Q\" to quit")

while True:
    input_str = (input("Enter a number"))

    if(input_str == 'Q'):
        print("Exited Successfully")
        break;

    input_number = int(input_str)

    if(input_number>= 0):
        print("Input number is positive")
    else:
        print("Input number is negative")


    


