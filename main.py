import sqlite3

def connect_db():
    try:
        conn = sqlite3.connect("students.db")
        print("Connected to database successfully.")
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
        return None
    
def create_table():
    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(""" 
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            grade TEXT NOT NULL ,
            email TEXT NOT NULL UNIQUE
        )
        """) 

        conn.commit()
        conn.close()
        print("Table created successfully.")
    except sqlite3.Error as e:
        print(f"Error creating table: {e}")

def add_student():
    print("\n--- ADD STUDENT ---")

    try:
        name = input("Enter student name: ").strip()
        if not name:
            print("Name cannot be empty.")
            return
        
        grade = input("Enter student grade: ").strip().upper()
        if not grade:
            print("Grade cannot be empty.")
            return
        
        email = input("Enter student email: ").strip()
        if '@' not in email or '.' not in email:
            print("Invalid email format.")
            return
        
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("INSERT INTO students (name, grade, email) VALUES (?, ?, ?)", (name, grade, email))

        conn.commit()
        conn.close()
        print(f"Student '{name}' added successfully.")

    except sqlite3.Error as e:
        print(f"Error adding student: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

def view_students():
    print("\n--- VIEW STUDENTS ---")
    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()

        if not students:
            print("No student records found.")
            return

        print(f"\n{'ID':<5} {'Name':<20} {'Grade':<10} {'Email':<30}")
        print("-" * 65)

        for student in students:
            id, name, grade, email = student
            print(f"{id:<5} {name:<20} {grade:<10} {email:<30}")

        print()


        conn.close()
    except sqlite3.Error as e:
        print(f"Error retrieving students: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

def update_student():
    print("\n--- UPDATE STUDENT ---")

    try:
        view_students()

        try:
            student_id = int(input("Enter the ID of the student to update: ").strip())
        except ValueError:
            print("Invalid ID format. Please enter a number.")
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        student = cursor.fetchone()

        if not student:
            print(f"No student found with ID {student_id}.")
            conn.close()
            return
        
        print(F"\nCurrent details for student ID {student_id}:")
        print(f"Name: {student[1]}")
        print(f"Grade: {student[2]}")
        print(f"Email: {student[3]}")

        new_name = input(f"Enter new name (leave blank to keep '{student[1]}'): ").strip()
        if not new_name:
            new_name = student[1]

        new_grade = input(f"Enter new grade (leave blank to keep '{student[2]}'): ").strip().upper()
        if not new_grade:
            new_grade = student[2]

        new_email = input(f"Enter new email (leave blank to keep '{student[3]}'): ").strip()
        if not new_email:
            new_email = student[3]
        elif '@' not in new_email or '.' not in new_email:
            print("Invalid email format.")
            conn.close()
            return
        
        cursor.execute("UPDATE students SET name = ?, grade = ?, email = ? WHERE id = ?", (new_name, new_grade, new_email, student_id))
        conn.commit()
        conn.close()
        print(f"Student ID {student_id} updated successfully.")

    except sqlite3.Error as e:
        print(f"Error updating student: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

def delete_student():
    print("\n --- DELETE STUDENT ---")

    try:
        view_students()

        try:
            student_id = int(input("Enter the ID of the student to delete: ").strip())
        except ValueError:
            print("Invalid ID format. Please enter a number.")
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        student = cursor.fetchone()

        if not student:
            print(f"No student found with ID {student_id}.")
            conn.close()
            return
        
        print(f"\nYou are about to delete the following student:")
        print(f"ID: {student[0]}")
        print(f"Name: {student[1]}")
        print(f"Grade: {student[2]}")
        print(f"Email: {student[3]}")

        confirm = input("Are you sure you want to delete this student? (y/n): ").strip().lower()
        
        if confirm != 'y':
            print("Deletion cancelled.")
            conn.close()
            return

        cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
        conn.commit()
        conn.close()
        print(f"Student ID {student_id} deleted successfully.")

    except sqlite3.Error as e:
        print(f"Error deleting student: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    """Main function that runs the student records manager."""
    print("=" * 40)
    print("    STUDENT RECORDS MANAGER")
    print("=" * 40)

    create_table()

    while True:
        print("\n--- MAIN MENU ---")
        print("[1] Add a student")
        print("[2] View all students")
        print("[3] Update a student")
        print("[4] Delete a student")
        print("[5] Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            update_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            print("\nExiting Student Records Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()