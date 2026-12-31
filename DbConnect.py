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