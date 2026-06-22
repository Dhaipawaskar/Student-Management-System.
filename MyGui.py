import tkinter as tk
from tkinter import ttk
from tkcalendar import DateEntry
from tkinter import messagebox
import sqlite3
from datetime import datetime


# Database setup
def init_db():
    conn = sqlite3.connect('student_management.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            student_id TEXT PRIMARY KEY,
            student_name TEXT NOT NULL,
            father_name TEXT,
            mother_name TEXT,
            contact TEXT,
            department TEXT,
            email TEXT,
            dob TEXT,
            address TEXT,
            gender INTEGER
        )
    ''')
    conn.commit()
    conn.close()


# Database operations
def add_student(student_id, name, father_name, mother_name, contact, department, email, dob, address, gender):
    try:
        conn = sqlite3.connect('student_management.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO students 
            (student_id, student_name, father_name, mother_name, contact, department, email, dob, address, gender)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (student_id, name, father_name, mother_name, contact, department, email, dob, address, gender))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        messagebox.showerror("Error", f"Database error: {str(e)}")
        return False


def get_student(student_id):
    try:
        conn = sqlite3.connect('student_management.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM students WHERE student_id = ?', (student_id,))
        student = cursor.fetchone()
        conn.close()
        return student
    except Exception as e:
        messagebox.showerror("Error", f"Database error: {str(e)}")
        return None


def delete_student(student_id):
    try:
        conn = sqlite3.connect('student_management.db')
        cursor = conn.cursor()
        cursor.execute('DELETE FROM students WHERE student_id = ?', (student_id,))
        conn.commit()
        rows_affected = cursor.rowcount
        conn.close()
        return rows_affected > 0
    except Exception as e:
        messagebox.showerror("Error", f"Database error: {str(e)}")
        return False


def get_all_students():
    try:
        conn = sqlite3.connect('student_management.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM students ORDER BY student_name')
        students = cursor.fetchall()
        conn.close()
        return students
    except Exception as e:
        messagebox.showerror("Error", f"Database error: {str(e)}")
        return []


# Clear all input fields - FIXED VERSION
def clear_fields():
    id_text.delete('1.0', 'end-1c')
    student_name_text.delete('1.0', 'end-1c')
    Father_name_text.delete('1.0', 'end-1c')
    Mother_name_text.delete('1.0', 'end-1c')
    Contact_text.delete('1.0', 'end-1c')
    course.set('')
    email_text.delete('1.0', 'end-1c')
    date_text.set_date(datetime.now().date())
    add_text.delete('1.0', 'end-1c')
    gender.set(0)


# Load student data into fields
def load_student_data(student):
    if student:
        id_text.delete('1.0', 'end-1c')
        id_text.insert('1.0', student[0])
        student_name_text.delete('1.0', 'end-1c')
        student_name_text.insert('1.0', student[1])
        Father_name_text.delete('1.0', 'end-1c')
        Father_name_text.insert('1.0', student[2])
        Mother_name_text.delete('1.0', 'end-1c')
        Mother_name_text.insert('1.0', student[3])
        Contact_text.delete('1.0', 'end-1c')
        Contact_text.insert('1.0', student[4])
        course.set(student[5])
        email_text.delete('1.0', 'end-1c')
        email_text.insert('1.0', student[6])
        try:
            date_text.set_date(datetime.strptime(student[7], '%m/%d/%y').date())
        except:
            date_text.set_date(datetime.now().date())
        add_text.delete('1.0', 'end-1c')
        add_text.insert('1.0', student[8])
        gender.set(student[9])


# Submit function
def submit_student():
    student_id = id_text.get('1.0', 'end-1c').strip()
    if not student_id:
        messagebox.showerror("Error", "Student ID is required!")
        return
    
    name = student_name_text.get('1.0', 'end-1c').strip()
    if not name:
        messagebox.showerror("Error", "Student Name is required!")
        return
    
    father_name = Father_name_text.get('1.0', 'end-1c').strip()
    mother_name = Mother_name_text.get('1.0', 'end-1c').strip()
    contact = Contact_text.get('1.0', 'end-1c').strip()
    department = course.get()
    email = email_text.get('1.0', 'end-1c').strip()
    dob = date_text.get()
    address = add_text.get('1.0', 'end-1c').strip()
    gender_value = gender.get()
    
    if add_student(student_id, name, father_name, mother_name, contact, department, email, dob, address, gender_value):
        messagebox.showinfo("Success", "Student record saved successfully!")
        clear_fields()
    else:
        messagebox.showerror("Error", "Failed to save student record!")


# Delete function
def delete_student_record():
    student_id = id_text.get('1.0', 'end-1c').strip()
    if not student_id:
        messagebox.showerror("Error", "Please enter Student ID to delete!")
        return
    
    if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete student with ID: {student_id}?"):
        if delete_student(student_id):
            messagebox.showinfo("Success", "Student record deleted successfully!")
            clear_fields()
        else:
            messagebox.showerror("Error", "Student ID not found!")


# Update function
def update_student():
    student_id = id_text.get('1.0', 'end-1c').strip()
    if not student_id:
        messagebox.showerror("Error", "Please enter Student ID to update!")
        return
    
    existing_student = get_student(student_id)
    if not existing_student:
        messagebox.showerror("Error", "Student ID not found!")
        return
    
    submit_student()


# View function
def view_students():
    students = get_all_students()
    if not students:
        messagebox.showinfo("Info", "No student records found!")
        return
    
    view_window = tk.Toplevel(root)
    view_window.title("Student Records")
    view_window.geometry("1000x400")
    
    tree_frame = tk.Frame(view_window)
    tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    scrollbar = ttk.Scrollbar(tree_frame)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    tree = ttk.Treeview(tree_frame, yscrollcommand=scrollbar.set, height=15)
    scrollbar.config(command=tree.yview)
    
    tree['columns'] = ("ID", "Name", "Father", "Mother", "Contact", "Department", "Email", "DOB", "Address", "Gender")
    
    tree.column("#0", width=0, stretch=False)
    tree.column("ID", width=80)
    tree.column("Name", width=120)
    tree.column("Father", width=120)
    tree.column("Mother", width=120)
    tree.column("Contact", width=100)
    tree.column("Department", width=150)
    tree.column("Email", width=150)
    tree.column("DOB", width=80)
    tree.column("Address", width=150)
    tree.column("Gender", width=80)
    
    tree.heading("ID", text="Student ID")
    tree.heading("Name", text="Student Name")
    tree.heading("Father", text="Father Name")
    tree.heading("Mother", text="Mother Name")
    tree.heading("Contact", text="Contact")
    tree.heading("Department", text="Department")
    tree.heading("Email", text="Email")
    tree.heading("DOB", text="Date of Birth")
    tree.heading("Address", text="Address")
    tree.heading("Gender", text="Gender")
    
    for student in students:
        gender_text = "Male" if student[9] == 1 else "Female" if student[9] == 2 else "Other"
        tree.insert("", tk.END, values=(
            student[0], student[1], student[2], student[3], 
            student[4], student[5], student[6], student[7], 
            student[8], gender_text
        ))
    
    tree.pack(fill=tk.BOTH, expand=True)
    
    def on_tree_select(event):
        selected_item = tree.selection()[0]
        values = tree.item(selected_item, 'values')
        if values:
            student_id = values[0]
            student = get_student(student_id)
            if student:
                load_student_data(student)
                view_window.destroy()
    
    tree.bind('<Double-Button-1>', on_tree_select)


# NEW: Search function 
def search_student():
    student_id = id_text.get('1.0', 'end-1c').strip()
    if not student_id:
        messagebox.showerror("Error", "Please enter Student ID to search!")
        return
    
    student = get_student(student_id)
    if student:
        load_student_data(student)
        messagebox.showinfo("Success", f"Student found: {student[1]}")
    else:
        messagebox.showinfo("Not Found", f"No student found with ID: {student_id}")


# Initialize the database
init_db()


# Create the main window
root = tk.Tk()
root.title("Student Management System")
root.geometry("700x700")


# GUI elements (your original code)
tk.Label(
    root,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial",16,"bold")
).pack()


stud=tk.Label(root,text="Student ID:")
stud.pack(anchor="w")


id_text = tk.Text(root,height=1,width=35)
id_text.pack(anchor="w")


student_name=tk.Label(root,text="Student Name:")
student_name.pack(anchor="w")
student_name_text=tk.Text(root,height=1,width=35)
student_name_text.pack(anchor="w")


Father_name=tk.Label(root,text="Father Name:")
Father_name.pack(anchor="w")
Father_name_text=tk.Text(root,height=1,width=35)
Father_name_text.pack(anchor="w")


Mother_name=tk.Label(root,text="Mother Name:")
Mother_name.pack(anchor="w")
Mother_name_text=tk.Text(root,height=1,width=35)
Mother_name_text.pack(anchor="w")


Contact=tk.Label(root,text="Contact no.")
Contact.pack(anchor="w")
Contact_text=tk.Text(root,height=1,width=35)
Contact_text.pack(anchor="w")


Course=tk.Label(root,text="Department:")
Course.pack(anchor="w")
course=ttk.Combobox(
    root,
    values=["Computer Engineering",
            "Mechanical Engineering",
            "Electrical Engineering",
            "Chemical Engineering",
            "Information Technology"],
    state="readonly",
    width=40
)
course.pack(anchor="w")


Email=tk.Label(root,text="Email:")
Email.pack(anchor="w")
email_text=tk.Text(root,height=1,width=35)
email_text.pack(anchor="w")


DateofBirth=tk.Label(root,text="Date Of Birth:")
DateofBirth.pack(anchor="w")
date_text=DateEntry(root)
date_text.pack(anchor="w")


Address=tk.Label(root,text="Address:")
Address.pack(anchor="w")
add_text=tk.Text(root,height=5,width=35)
add_text.pack(anchor="w")


Gender=tk.Label(root,text="Gender:")
Gender.pack(anchor="w")
gender = tk.IntVar()
tk.Radiobutton(root, text="Male", variable=gender, value=1).pack(anchor=tk.W)
tk.Radiobutton(root, text="Female", variable=gender, value=2).pack(anchor=tk.W)


button_frame = tk.Frame(root)
button_frame.pack(pady=15)


# NEW: Search button added (just before Submit button)
search_button = tk.Button(
    button_frame,
    text="Search",
    command=search_student,
    width=10
)
search_button.pack(side=tk.LEFT,padx=5)


submit_button = tk.Button(
    button_frame,
    text="Submit",
    command=submit_student,
    width=10
)
submit_button.pack(side=tk.LEFT,padx=5)


delete_button = tk.Button(
    button_frame,
    text="Delete",
    command=delete_student_record,
    width=10
)
delete_button.pack(side=tk.LEFT,padx=5)


update_button = tk.Button(
    button_frame,
    text="Update",
    command=update_student,
    width=10
)
update_button.pack(side=tk.LEFT,padx=5)


view_button = tk.Button(
    button_frame,
    text="View",
    command=view_students,
    width=10
)
view_button.pack(side=tk.LEFT,padx=5)


root.mainloop()