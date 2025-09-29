import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Load schema from database.sql
with open("database.sql", "r") as f:
    cursor.executescript(f.read())

def add_student():
    roll_no = int(input("Enter Roll No: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    marks = float(input("Enter Marks: "))
    try:
        cursor.execute("INSERT INTO students (roll_no, name, age, marks) VALUES (?, ?, ?, ?)", 
                       (roll_no, name, age, marks))
        conn.commit()
        print("✅ Student added successfully!")
    except sqlite3.IntegrityError:
        print("⚠️ Roll No already exists!")

def view_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    if not students:
        print("⚠️ No students found.")
    else:
        print("\n--- Student Records ---")
        for s in students:
            print(f"Roll No: {s[0]}, Name: {s[1]}, Age: {s[2]}, Marks: {s[3]}")

def update_student():
    roll_no = int(input("Enter Roll No of student to update: "))
    new_marks = float(input("Enter new marks: "))
    cursor.execute("UPDATE students SET marks = ? WHERE roll_no = ?", (new_marks, roll_no))
    if cursor.rowcount == 0:
        print("⚠️ No student found with that Roll No.")
    else:
        conn.commit()
        print("✅ Marks updated successfully!")

def delete_student():
    roll_no = int(input("Enter Roll No of student to delete: "))
    cursor.execute("DELETE FROM students WHERE roll_no = ?", (roll_no,))
    if cursor.rowcount == 0:
        print("⚠️ No student found with that Roll No.")
    else:
        conn.commit()
        print("✅ Student deleted successfully!")

def menu():
    while True:
        print("\n====== Student Database Menu ======")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student Marks")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Try again.")

menu()
conn.close()
