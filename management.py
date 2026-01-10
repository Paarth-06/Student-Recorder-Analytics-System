from logger import log
from file_handler import *
import random
# This file focuses on student actions such as
# Add student, view student(s), remove student,  find student

class Management:

    def __init__(self):
        self.file_handler = Writing()
        self.logger = log()
        self.student_data = {} #stores data of all students...
    def rec(self): #This method triggers recovering data and assings the upto date data to self.student_data
        self.file_handler.recovering_data()
        self.student_data = self.file_handler.data
        self.logger.info("Data recovered for management...")

    def add_students(self,name,age,gender,course,year): #Method for adding students
        self.logger.info("Adding student triggered...")
        
        self.rec()
        self.roll = random.randint(0,9999)
        while self.roll in self.student_data["Student"]:
            self.roll = random.randint(0,9999)
        self.name = name
        self.age = age
        self.gender = gender
        self.course = course
        self.year = year
        self.file_handler.data["Student"][self.roll] = {
            "Name" : name,
            "Age" : age,
            "Gender" : gender,
            "Course" : course,
            "Year" : year
        }
        self.file_handler.writing() #writing back the changes made into the json to update...
        self.logger.debug("Data was written successfully...")
        print(f"Student Added successfully.... \nName : {name} \nAge : {age} \nGender : {gender} \nCourse : {course} \nYear : {year} \nRoll Number : {self.roll}")
        self.logger.info("Student added successfully....")

    def remove_student(self,roll):
        self.rec() #recovering data
        print(self.student_data)
        if roll in self.student_data["Student"]: #checking if student's roll number exist in the data or not
            self.logger.info("Student found...")
            self.student_data["Student"].pop(roll,None)
            print("Student removed successfully...")
        else:
            print("Sorry the roll number does not exist..")
            self.logger.info("Student removed successfully....")
        self.file_handler.data = self.student_data
        self.file_handler.writing()

    def view_all_students(self):
        self.rec()
        print(f"All the students are : \n{self.student_data}")
        self.logger.info(f"Data reterieved for all student...")
    
    def find_student(self,roll):
        print(f"The student's data is as followed : \n{self.file_handler.recover(roll)}")
        self.logger.info(f"Data retreieved for student : {roll}")
