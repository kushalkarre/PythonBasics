# 20_studentmarks.py
# Description: Menu-based program that stores student names and marks in a dictionary and lets the user add, update, search, and display students
# Author: Kushal Karre
# Date: 2026-12-21

'''
 Create a dictionary 
• Keys = student names
• Values = marks (integer)
Write a menu-based program where user presses a key ('A', 'B', 'C', 'D')
depending on the operation they want to perform on the dictionar

1. - Add a student A
2. - Update marks B
3. - Search for a student C
4. - Display all students and marks D
5. - Exit the program E
'''

student_info = {}

while True :

    user_input = input(""
                        "Enter your choice (A/B/C/D/E):\n" 
                        "1. - Add a student A\n" 
                        "2. - Update marks B\n"
                        "3. - Search for a student C\n"
                        "4. - Display all students and marks D\n"
                        "5. - Exit the program E\n").strip().upper()

    if user_input == 'A':
        
        student_name , student_cgpa = input("\nEnter student name and its cgpa ").split()
       
        if(student_info.get(student_name) == None):
            student_info[student_name] = int(student_cgpa)
            print(f"\n{student_info} successfully added...")
        else:
            print("Student Info Already exists. Use update option to update student info")

    if user_input == 'B':

        student_name = input("\nEnter student name whose marks you want to update")

        if(student_info.get(student_name) !=  None):
            student_cgpa = input("Enter student cgpa to update it")
            student_info[student_name] = int(student_cgpa)
        else:
            print("\n such info does not exist!!")
    if user_input == 'C':
        student_name = input("\nEnter student name you want to search")

        if(student_info.get(student_name) != None):
            print({student_name: student_info[student_name]})
        else:
            print("\n could not found details of such student")    
  
    if user_input == 'D':
        print(f"\n{student_info}")

    if user_input == 'E':
        print("\n Exited successfully...")    
        break

    elif user_input not in ('A', 'B', 'C', 'D'):
        print("\nInvalid Input Try Again")


   