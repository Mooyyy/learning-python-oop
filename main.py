import Student
import DbConnect

dbcon = DbConnect.DbConnect()

def displayStudents():
    dbcon.displayStudent()

displayStudents()