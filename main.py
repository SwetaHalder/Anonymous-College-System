# Anonymous College Confession System 

from pymongo import MongoClient
from datetime import datetime
import random

#-------------------------------------- MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["anonymous_college_confession_db"]

students_col = db["students"]
confessions_col = db["confessions"]

#------------------- Fixed credentials
FACULTY_USERNAME = "faculty"
FACULTY_PASSWORD = "fac123"

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


# ------------------------------
# Helper functions
# ------------------------------
def generate_student_id():
    # Generate unique ID 
    while True:
        sid = "STU" + str(random.randint(1000, 9999))
        if students_col.find_one({"student_id": sid}) is None:
            return sid


def pause():
    input("\nPress Enter to continue...")


# ------------------------------
# Student module
# ------------------------------
def register_student():
    print("\n--- Student Register ---")
    name = input("Enter your name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    sid = generate_student_id()
    students_col.insert_one({
        "name": name,
        "student_id": sid,
        "created_at": datetime.now()
    })
    print(f"Registration successful. Your Student ID: {sid}")


def student_login():
    print("\n--- Student Login ---")
    sid = input("Enter Student ID: ").strip().upper()    #strip : aage piche ki space delete kr deta hai
    student = students_col.find_one({"student_id": sid})

    if not student:
        print("Invalid Student ID.")
        return

    print(f"Welcome, {student['name']}!")
    student_dashboard(sid)


def submit_confession(student_id):
    print("\n--- Submit Anonymous Confession ---")
    text = input("Write your confession: ").strip()
    if not text:
        print("Confession cannot be empty.")
        return

    confessions_col.insert_one({
        "student_id": student_id,
        "confession_text": text,
        "created_at": datetime.now()
    })
    print("Confession submitted successfully.")


def view_own_history(student_id):
    print("\n--- Your Confession History ---")
    confs = list(confessions_col.find({"student_id": student_id}))

    if not confs:
        print("No confessions found.")
        return

    for i, c in enumerate(confs, start=1):
        print(f"\n{i}. {c['confession_text']}")
        print(f"   Date: {c['created_at']}")


def student_dashboard(student_id):
    while True:
        print("\n=== Student Dashboard ===")
        print("1. Submit Confession")
        print("2. View My Confession History")
        print("3. Logout")
        choice = input("Choose option: ").strip()

        if choice == "1":
            submit_confession(student_id)
            pause()
        elif choice == "2":
            view_own_history(student_id)
            pause()
        elif choice == "3":
            print("Student logout successful.")
            break
        else:
            print("Invalid choice.")


# ------------------------------
# Faculty module
# ------------------------------
def faculty_login():
    print("\n--- Faculty Login ---")
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if username == FACULTY_USERNAME and password == FACULTY_PASSWORD:
        print("Faculty login successful.")
        faculty_dashboard()
    else:
        print("Invalid faculty credentials.")


def view_all_confessions():
    print("\n--- All Student Confessions ---")
    confs = list(confessions_col.find())

    if not confs:
        print("No confessions available.")
        return

    for c in confs:
        print("\n----------------------------")
        print(f"Confession ID : {c['_id']}")
        print(f"Student ID    : {c['student_id']}")
        print(f"Text          : {c['confession_text']}")
        print(f"Date          : {c['created_at']}")


def delete_confession():
    print("\n--- Delete Confession ---")
    cid = input("Enter Confession ID to delete: ").strip()

    target = None
    for c in confessions_col.find():
        if str(c["_id"]) == cid:
            target = c
            break

    if not target:
        print("Confession ID not found.")
        return

    confessions_col.delete_one({"_id": target["_id"]})
    print("Confession deleted successfully.")


def faculty_dashboard():
    while True:
        print("\n=== Faculty Dashboard ===")
        print("1. View All Confessions")
        print("2. Delete Confession")
        print("3. Logout")
        choice = input("Choose option: ").strip()

        if choice == "1":
            view_all_confessions()
            pause()
        elif choice == "2":
            delete_confession()
            pause()
        elif choice == "3":
            print("Faculty logout successful.")
            break
        else:
            print("Invalid choice.")


# ------------------------------
# Admin module
# ------------------------------
def admin_login():
    print("\n--- Admin Login ---")
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        print("Admin login successful.")
        admin_dashboard()
    else:
        print("Invalid admin credentials.")


# delete student account
def delete_student():
    print("\n--- Delete Student Account ---")
    s_id = input("Enter Student ID to delete: ").strip()

    t = None
    for c in students_col.find():
        if str(c["student_id"]) == s_id:
            t = c
            break

    if not t:
        print("Student ID not found.")
        return

    students_col.delete_one({"student_id": t["student_id"]})
    confessions_col.delete_many({"student_id": t["student_id"]})
    print("Student account deleted successfully.")


def admin_dashboard():
    while True:
        print("\n=== Admin Dashboard ===")
        print("1. View Total Students")
        print("2. View Total Confessions")
        print("3. Delete Student Account")
        print("4. Logout")
        choice = input("Choose option: ").strip()

        if choice == "1":
            total_students = students_col.count_documents({})
            print(f"Total Students: {total_students}")
            pause()
        elif choice == "2":
            total_confessions = confessions_col.count_documents({})
            print(f"Total Confessions: {total_confessions}")
            pause()
        elif choice == "3":
            delete_student()
            pause()
        elif choice == "4":
            print("Admin logout successful.")
            break
        else:
            print("Invalid choice.")


# ------------------------------
# Main menu
# ------------------------------
def main():
    while True:
        print("\n====================================")
        print(" Anonymous College Confession System")
        print("====================================")
        print("1. Student Register")
        print("2. Student Login")
        print("3. Faculty Login")
        print("4. Admin Login")
        print("5. Exit")

        choice = input("Choose option: ").strip()

        if choice == "1":
            register_student()
            pause()
        elif choice == "2":
            student_login()
            pause()
        elif choice == "3":
            faculty_login()
            pause()
        elif choice == "4":
            admin_login()
            pause()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()