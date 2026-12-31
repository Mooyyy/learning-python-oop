from tkinter import *
from tkinter import ttk

class AppController:
    def __init__(self, dbcon=None):
        self.dbcon = dbcon
        self.root = Tk()
        self.root.title("Student Management Records")

        frm = ttk.Frame(self.root, padding=50)
        frm.grid()
        ttk.Label(frm, text="Student Management").grid(column=0, row=0)
        ttk.Button(frm, text="Display Students", command=self.displayStudents).grid(column=0, row=1)
        #ttk.Button(frm, text="Quit", command=self.addStudent).grid(column=0, row=2)


        # Disable resizing for both width (x) and height (y)
        self.root.resizable(False, False)



    def displayStudents(self):
        if self.dbcon is not None:
            self.dbcon.displayStudent()
        else:
            print("Database connection not established.")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = AppController()
    app.run()