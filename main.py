from logger import log
from management import Management
from student_actions import Student
from file_handler import Recovery
# This is the main CLI interface file
recovery=  Recovery()
recovery.recovering_data()
logger = log()

def main():
    print("Welcome to System School....\n")
    logger.info("User Started the program...")
    while True:
            print("1.Management Menu \n2.Student Menu \n3.Exit")
            response = int(input("Enter your response : "))
            if response == 1:
                logger.debug("User chose Management Menu")
                mag = Management()
                print("\n1.Add Student \n2.Remove Student \n3.Find student profile \n4.Show all students \n5.Exit")
                mag_response = int(input("Enter your response : "))
                if mag_response == 1:
                    logger.debug("Adding student..")
                    name = input("Enter your name : ")
                    age = int(input("Enter your age : "))
                    gender = input("Enter your gender : ")
                    course = input("Enter your course : ")
                    year = int(input("Enter academic year : "))
                    mag.add_students(name,age,gender,course,year)
                elif mag_response == 2:
                    logger.debug("Removing Student...")
                    roll = input("Enter your roll number : ")
                    mag.remove_student(roll)
                elif mag_response == 3:
                    logger.debug("Finding student...")
                    roll = input("Enter your roll number : ")
                    mag.find_student(roll)
                elif mag_response == 4:
                    logger.debug("Loading all students data...")
                    print("Students : \n",mag.view_all_students())
                elif mag_response == 5:
                    logger.info("User exited the program...")
                    break

            elif response == 2:
                logger.info("User chose student menu...")
                stu = Student()
                print("\n1.Add marks \n2.Update marks \n3.Remove marks & subject \n4.Calculate Average \n5.Calculate cgpa \n6.Exit")
                stu_response = int(input("Enter your response : "))
                if stu_response == 1:
                    logger.debug("Adding marks...")
                    roll = input("Enter your roll number : ")
                    subject = input("Enter subject name : ")
                    marks = float(input("Enter marks : "))
                    stu.add_marks(roll,subject,marks)
                elif stu_response == 2:
                    logger.debug("Updating marks...")
                    roll = input("Enter roll number : ")
                    subject = input("Enter subject name : ")
                    marks = float(input("Enter the updated marks : "))
                    stu.update_marks(roll,subject,marks)
                elif stu_response == 3:
                    logger.debug("Removing subject and it's marks...")
                    roll = input("Enter roll number : ")
                    subject = input("Enter subject : ")
                    stu.remove_subject(roll,subject)
                elif stu_response == 4:
                    logger.debug("Calculating average of the student...")
                    roll= input("Enter your roll number : ")
                    print(f"Average of the student is : {stu.calculate_avg(roll)}")
                elif stu_response == 5:
                    logger.debug("Calculating cgpa of the student....")
                    roll = input("Enter your roll number : ")
                    print(f"Cgpa of the student is : {stu.calculate_cgpa(roll)}")
                elif stu_response == 6:
                    logger.info("User exited the program...")
                    break
                else:
                    logger.warning("User entered invalid input...")
                    print("Enter a valid response...")

            elif response == 3:
                logger.warning("User entered inavlid input...")
                break
main()