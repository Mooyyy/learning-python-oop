import mysql.connector

class DbConnect:
    def connect(self):
        dbcon = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="student_db_records"
        )

        if dbcon.is_connected():
            print("Successfully connected to MYSQL")

            return dbcon
        return None

    # Function to display students
    def displayStudent(self):
        connection = self.connect()
        if not connection:
            return

        cursor = connection.cursor()
        cursor.execute("SELECT * FROM STUDENTS")
        results = cursor.fetchall()

        for students in results:
            print(students)

        cursor.close()
        connection.close()
        return results

    # Function to add student
    def addStudent(self, student):
        connection = self.connect()
        if not connection:
            return

        cursor = connection.cursor()
        sql = "INSERT INTO STUDENTS (studNum, firstName, lastName, department, course) VALUES (%s, %s, %s, %s, %s)"
        values = (student.studNum, student.firstName, student.lastName, student.department, student.course)
        cursor.execute(sql, values)
        connection.commit()

        print("Student added successfully.")

        cursor.close()
        connection.close()