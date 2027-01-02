from tkinter import *
from tkinter import ttk, messagebox

class AppController:
    def __init__(self, dbcon=None):
        self.dbcon = dbcon
        self.root = Tk()
        self.root.title("Student Management Records")
        self.root.resizable(False, False)

        self.current_frame = None  # Initialize current_frame to None
        self.show_home_frame()        

    def show_home_frame(self):
        if self.current_frame is not None:
            self.current_frame.destroy()  # Destroy the current frame before showing the home frame

        frm = ttk.Frame(self.root, padding=50)
        frm.grid(sticky="nsew")
        self.current_frame = frm  # Store the current frame reference

        ttk.Label(frm, text="Student Management", font=("Segoe UI", 14, "bold")).grid(
            column=0, row=0, pady=(0, 15)
        )
        ttk.Button(frm, text="Display Students", command=self.displayStudents).grid(
            column=0, row=1, pady=5
        )
        ttk.Button(frm, text="Add Student", command=self.addStudent).grid(
            column=0, row=2, pady=5)

    def addStudent(self):
        if self.dbcon is None:
            print("Database connection is not established. Cannot add student.")
            return

        # Destroy current frame
        if self.current_frame is not None:
            self.current_frame.destroy()

        # Create Add Student Frame
        frm = ttk.Frame(self.root, padding=30)
        frm.grid(sticky="nsew")
        self.current_frame = frm  # Store the current frame reference

        # Title
        ttk.Label(frm, text="Add New Student", font=("Segoe UI", 13, "bold")).grid(column=0, row=0, columnspan=2, pady=15)

        # Student Number
        ttk.Label(frm, text="Student Number:").grid(column=0, row=1, padx=10, pady=5, sticky="w")
        student_number = ttk.Entry(frm, width=30)
        student_number.grid(column=1, row=1, pady=5)

        # First Name
        ttk.Label(frm, text="First Name:").grid(
            column=0, row=2, padx=10, pady=5, sticky="w"
        )
        first_name = ttk.Entry(frm, width=30)
        first_name.grid(column=1, row=2, pady=5)

        # Last Name
        ttk.Label(frm, text="Last Name:").grid(
            column=0, row=3, padx=10, pady=5, sticky="w"
        )
        last_name = ttk.Entry(frm, width=30)
        last_name.grid(column=1, row=3, pady=5)

        # Department
        ttk.Label(frm, text="DEpartment:").grid(
            column=0, row=4, padx=10, pady=5, sticky="w"
        )
        department = ttk.Entry(frm, width=30)
        department.grid(column=1, row=4, pady=5)

        # Course
        ttk.Label(frm, text="Course:").grid(
            column=0, row=5, padx=10, pady=5, sticky="w"
        )
        course = ttk.Entry(frm, width=30)
        course.grid(column=1, row=5, pady=5)
        
        
    def displayStudents(self):
        if self.dbcon is not None:
            self.current_frame.destroy()  # Destroy the current frame before displaying students

            self.dbcon.displayStudent() # Display student records on console / terminal
        else:
            print("Database connection is not established. Cannot display students.")
        
        frm = ttk.Frame(self.root, padding=20)
        frm.grid(sticky="nsew")
        self.current_frame = frm  # Store the current frame reference
        ttk.Label(frm, text="Student Records", font=("Segoe UI", 13, "bold")).grid(column=0, row=0, columnspan=2, pady=10)

        # Define table columns (adjust keys to match your database columns)
        columns = ("student number","first name", "last name", "department", "course")
        tree = ttk.Treeview(frm, columns=columns, show="headings", height=8)

        tree.heading("student number", text="Student Number")
        tree.heading("first name", text="First Name")
        tree.heading("last name", text="Last Name")
        tree.heading("department", text="Department")
        tree.heading("course", text="Course")

        tree.column("student number", width=60, anchor="center")
        tree.column("first name", width=100, anchor="w")
        tree.column("last name", width=100, anchor="w")
        tree.column("department", width=100, anchor="center")
        tree.column("course", width=100, anchor="center")

        scrollbar = ttk.Scrollbar(frm, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        tree.grid(column=0, row=1, sticky="nsew")
        scrollbar.grid(column=1, row=1, sticky="ns")

        # Load records from database
        records = self._fetch_student_records()
        for row in records:
            tree.insert("", END, values=row)

        ttk.Button(frm, text="Back", command=self.root.quit).grid(column=0, row=2, pady=10)

    def _fetch_student_records(self):
        if self.dbcon is None:
            print("Database connection is not established. Cannot fetch student records.")
            return []
        result = self.dbcon.displayStudent()  # Fetch student records from the database
        if not result:
            print("No student records found.")
            return []

        rows = []
        for item in result:
            if isinstance(item, dict):
                rows.append((item.get("student_number"), item.get("first_name"), item.get("last_name"), item.get("department"), item.get("course"),
                ))
            else:
                rows.append(item)  # Assuming item is a tuple or list
        return rows
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = AppController()
    app.run()