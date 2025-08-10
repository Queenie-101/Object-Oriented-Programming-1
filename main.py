#creating a class
class Student:
    #constructor-assign variables to the class
    def __init__(self,name,age,grade,school):
        #declare the varibles
        self.name=name
        self.age=age
        self.grade=grade
        self.school=school
    #create a method to display the student data
    def display_details(self):
        print("---student details---")#heading
        print("Name:",self.name)#accessing the variables
        print("Age:",self.age)
        print("Grade:",self.grade)
        print("School:",self.school)
#ask for inputs
name=input("Enter your name:")
age=input("Enter your age:")
grade=input("Enter your grade:")
school=input("Enter your school:")
#create an object to execute the class
student1=Student(name,age,grade,school)
#display the details-call the display method
student1.display_details()