from logger import log
from file_handler import *
# This file has all the student actions such as :
# Add subject marks, update subject marks, calculate cgpa, percentage

class Student:
    def __init__(self):
        self.students_info = {}
        self.file_handler = Writing()
        self.logger = log()
    
    def recover_data(self):
        self.file_handler.recovering_data()
        self.students_info = self.file_handler.data
        self.logger.info("Data recovered for management...")

    def add_marks(self,roll,subject,marks):
        self.recover_data()
        if roll in self.students_info["Student"]:
            if "Marks" not in self.students_info["Student"][roll]:
                self.students_info["Student"][roll]["Marks"] = {}
            self.students_info["Student"][roll]["Marks"][subject] = marks #creating a new key value pair of Marks as key, then a dictionary where the key is subject and value is the marks -> 'Marks' : {'Maths' : 82}
            self.file_handler.data = self.students_info #passing the updated data to the file handler data 
            self.file_handler.writing() #writing back the updated data into the json
            print(f"{subject} added successfully with marks {marks}..")
            self.logger.info(f"For {roll} {subject} added successfully with marks {marks}..")
        else:
            print("Student not found, please try again with a valid roll number...")
            self.logger.warning("User entered an invalid roll number..")
        
    def update_marks(self,roll,subject,update_marks):
        self.recover_data()
        if roll in self.students_info["Student"]:
            self.logger.info("Student found..")
            if subject in self.students_info["Student"][roll]["Marks"]:
                self.students_info["Student"][roll]["Marks"][subject] = update_marks
                self.file_handler.data = self.students_info
                self.file_handler.writing()
                print(f"Marks for {subject} was update to {update_marks}")
                self.logger.info(f"For {roll} Marks for {subject} was updated to {update_marks}")
            else:
                print("Sorry the subject does not exist..")
                self.logger.debug("User entered an invalid subject...")
                return
        else:
            print("Student not found, please try again with a valid roll number..")
            self.logger.warning("User entered an invalid roll number...")
            return
        
    def remove_subject(self,roll,subject):
        self.recover_data()
        if roll in self.students_info["Student"]:
            self.logger.info("Student found...")
            if subject in self.students_info["Student"][roll]["Marks"]:
                self.students_info["Student"][roll]["Marks"].pop(subject,None)
                self.file_handler.data = self.students_info
                self.file_handler.writing()
                print(f"Removed {subject} successfully...")
                self.logger.info(f"For {roll} {subject} was removed..")
            else:
                print("Sorry the subject entered does not exist, please enter a valid subject...")
                self.logger.debug("User entered a invalid subject...")
                return
        else:
            print("Student not found, please try again with a valid roll number..")
            self.logger.warning("User entered an invalid roll number...")
            return
        
    def calculate_avg(self,roll):
        self.recover_data()
        if roll in self.students_info["Student"]:
            self.logger.info("Student found...")
            if not self.students_info["Student"][roll]["Marks"]:
                self.logger.warning("No marks available to calculate average")
                return 0
            self.logger.info(f"Avg for {roll} is {sum(self.students_info["Student"][roll]["Marks"].values())/len(self.students_info["Student"][roll]["Marks"])}")
            return sum(self.students_info["Student"][roll]["Marks"].values())/len(self.students_info["Student"][roll]["Marks"])
        else:
            print("Sorry the roll number does not exist..")
            self.logger.warning("User entered an invalid roll number...")
            return
    
    def calculate_cgpa(self,roll):
        if roll in self.students_info["Student"]:
            self.logger.info("Student found...")
            self.logger.info(f"Cgpa for the student {roll} is : {round(self.calculate_avg(roll)/10,2)}")
            return round(self.calculate_avg(roll)/10,2)
        else:
            print("Sorry the roll number does not exist..")
            self.logger.warning("User entered an invalid roll number...")
            return