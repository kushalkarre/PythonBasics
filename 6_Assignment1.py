# 6_Assignment1.py - UserInput Example
# Description: Assignment 1
# Author: Kushal Karre
# Date: 2026-12-12

# '''
# Write a program that asks the user for their name and age, then prints a
# sentence like => Hello Shradha, you are 21 years old!
# '''

# name = input("Enter Your name ")
# age = int(input("Enter you age"))

# print("Hello",name,",","Your are",age,"years old!")

# print(f"Hello {name}, you are {age} years old!")

# '''
# Take two numbers as input from the user and print their
# sum, difference, product, and quotient
# '''

# number1 = int(input("Enter first number"))
# number2 = int(input("Enter second number"))

# sum = number1+number2
# difference  = number1-number2
# product = number1 * number2
# quotient = number1/ number2

# print(
# "Sum is :",sum,"\n",
# "Difference is :",difference,"\n",
# "Product is :",product,"\n",
# "quotient is :",quotient,"\n",
# )

# '''
# Ask the user to enter two integers and one float. Convert them all to floats
# and print their averag
# '''

# firstNo = int(input("Enter First Number"))
# secondNo = int(input("Enter Second Number"))
# ThirdNo = float(input("Enter Third Number"))

# average = (float(firstNo) + float(secondNo) + float(ThirdNo))/ 3

# print("The average of Three numbers is", average)


# '''
# The user enters a string containing a number (e.g., ). Convert it to:Q4 "45"
# • an integer
# • a float
# • a string again
# Print all three values with their types
# '''

# userInput = input("Enter a string containing number")

# print("Integer is:", int(userInput))
# print("Float is:", float(userInput))
# print("String is:", userInput)

# '''
# Evaluate and print the result of the following expression:Q5
# x = 10 + 3 * 2 ** 2
# '''

# x = 10 + 3 * 2 ** 2
# print(x)

# '''
# Write a program to values of two numbers entered by the user
# '''

# firstNo = int(input("Enter first Number"))       #30
# secondNo = int(input("Enter second Number"))     #20 

# firstNo = firstNo - secondNo
# secondNo = firstNo + secondNo
# firstNo = secondNo - firstNo

# print("First Number is :",firstNo)
# print("Second Number is :",secondNo)

# '''
# Ask the user for a temperature in Celsius (string input). Convert it to ,
# then calculate and print temperature in Fahrenheit.

# Conversion formula: FahrenheitTemp = (CelsiusTemp ∗ (9/5)) +32
# '''

# CelsiusTemp = float(input("Enter temperature in Celsius"))

# Fahrenheit = ((CelsiusTemp) * (9/5)+32)

# print("Temperature in Fahrenheit is", Fahrenheit)

# '''
# Take the radius ( ) as user input and print the area.Q8 r
# Use the formula: π * (value of π = 3.14)
# '''

# PI = 3.14

# r = float(input("Enter radius"))

# area = PI * r * r
# print("Area of  circle is",area)

# '''
# Ask the user for: Principal (P), Rate (R), Time (T). Convert all to float and
# compute simple interest:
# SI = (P ∗ R ∗ T )/100
# '''

# P,R,T = map(float,input("Enter P,R,T").split())

# SI = (P * R * T)/100

# print("simple Interest is ", SI)

'''
Take a decimal number as input (like 45.78) and output its 
• integer part - 45
• fractional part - .78
'''

input_number = float(input("Enter a number"))

input_interger = int(input_number)

fraction_part  = input_number%input_interger

print("Fraction Part is :",fraction_part)

