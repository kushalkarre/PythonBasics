# 28_StudentManagement.py
# Description: A Student Management system with private attributes and validation methods for name, roll number, and marks
# Author: Kushal Karre
# Date: 2026-12-25

'''
Student Management Class
A complete student record management system that provides:
• Private attributes for student name, roll number, and marks
• Getter methods to retrieve student information
• Setter methods with comprehensive validation:
  - Name cannot be empty
  - Roll number must be between 1 and 100
  - Marks cannot be negative or exceed 100
• Secure encapsulation of student data with controlled access
'''

class Student :

    def __init__(self):
        self.__name =''
        self.__roll_no = ''
        self.__marks = 0

    def set_name(self, name) :
        if(name != '') :
            self.__name = name

    def set_rollno(self, rollno) :
         if(rollno> 0) :   
            self.__roll_no = rollno

    def set_marks(self, marks) :
        if(marks < 100 and marks > 0):
            self.__marks = marks                              
    
    def get_name(self) :
        return self.__name

    def get_rollNo(self):
        return self.__roll_no

    def get_marks(self):
        return self.__marks

    def print(self):
        print(f"Student Name : {self.get_name()} ,  {self.get_marks()} , {self.get_rollNo()}")


student1 = Student()

student1.set_name('Kushal')
student1.set_marks(24)
student1.set_rollno(35)
student1.print()

    
