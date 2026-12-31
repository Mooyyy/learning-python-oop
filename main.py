import Student
import DbConnect

dbcon = DbConnect.DbConnect()

# Function to display students
def displayStudents():
    dbcon.displayStudent()

displayStudents()