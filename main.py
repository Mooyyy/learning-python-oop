import Student
import DbConnect
import AppController

dbcon = DbConnect.DbConnect()
app = AppController.AppController(dbcon)
app.run()

# Function to display students
def displayStudents():
    dbcon.displayStudent()


#displayStudents()