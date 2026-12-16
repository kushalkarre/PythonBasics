# 12_Calculator.py
# Description: Performs arithmetic operations on two numbers
# Author: Kushal Karre
# Date: 2026-12-16

def calculator(a,b,operation):
    if(operation =='*'):
        return a*b
    if(operation =='/'):
        return a/b
    if(operation =='+'):
        return a+b
    if(operation =='-'):
        return a-b

firstNumber = float(input("Enter first number"))
secondNumber = float(input("Enter second number"))                

operation = input("Enter \"* \"/ \"+ \"- ")

print(calculator(firstNumber,secondNumber,operation))