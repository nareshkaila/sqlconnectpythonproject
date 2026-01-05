import tkinter as tk
from tkinter import messagebox
import mysql.connector

# ----------------- DATABASE CONNECTION -----------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345678",
    database="pythondb"
)

cursor = conn.cursor()

# ----------------- MAIN WINDOW -----------------
root = tk.Tk()
root.title("Employee Registration")
root.geometry("800x500")

# ----------------- TITLE -----------------
tk.Label(
    root,
    text="Employee Registration",
    fg="red",
    font=("Arial", 25, "bold")
).pack(pady=20)

# ----------------- FORM FRAME -----------------
frame = tk.Frame(root)
frame.pack(pady=20)

# Labels
tk.Label(frame, text="Employee ID").grid(row=0, column=0, padx=10, pady=5, sticky="w")
tk.Label(frame, text="Employee Name").grid(row=1, column=0, padx=10, pady=5, sticky="w")
tk.Label(frame, text="Mobile").grid(row=2, column=0, padx=10, pady=5, sticky="w")

# Entry Fields
emp_id_entry = tk.Entry(frame)
emp_name_entry = tk.Entry(frame)
mobile_entry = tk.Entry(frame)

emp_id_entry.grid(row=0, column=1, padx=10, pady=5)
emp_name_entry.grid(row=1, column=1, padx=10, pady=5)
mobile_entry.grid(row=2, column=1, padx=10, pady=5)

# ----------------- FUNCTIONS -----------------
def save_employee():
    emp_id = emp_id_entry.get()
    emp_name = emp_name_entry.get()
    mobile = mobile_entry.get()

    if emp_id == "" or emp_name == "" or mobile == "":
        messagebox.showerror("Error", "All fields are required")
        return

    try:
        cursor.execute(
            "INSERT INTO employee (emp_id, emp_name, mobile) VALUES (%s, %s, %s)",
            (emp_id, emp_name, mobile)
        )
        conn.commit()
        messagebox.showinfo("Success", "Employee Registered Successfully")

        emp_id_entry.delete(0, tk.END)
        emp_name_entry.delete(0, tk.END)
        mobile_entry.delete(0, tk.END)

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", str(err))

# ----------------- BUTTON -----------------
tk.Button(
    root,
    text="Register Employee",
    command=save_employee,
    bg="green",
    fg="white",
    font=("Arial", 12)
).pack(pady=20)

# ----------------- RUN APP -----------------
root.mainloop()
