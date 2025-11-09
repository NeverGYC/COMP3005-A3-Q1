# Warden Guo
# 101237545
# Student Database Management System
# This application demonstrates all CRUD operations on the students table

from datetime import date, datetime
from database_connection import get_database_connection
from student_manager import StudentManager


def print_menu():
    # Display the main menu options
    print("\n" + "="*60)
    print("     STUDENT DATABASE MANAGEMENT SYSTEM")
    print("          COMP3005 - Assignment 3 Q1")
    print("="*60)
    print("\n[1] Get All Students (getAllStudents)")
    print("[2] Add New Student (addStudent)")
    print("[3] Update Student Email (updateStudentEmail)")
    print("[4] Delete Student (deleteStudent)")
    print("[5] Run Demo (All Functions)")
    print("[0] Exit")
    print("-"*60)


def get_date_input(prompt: str) -> date:
    # Helper function to get and validate date input from user
    # Expects date in YYYY-MM-DD format
    while True:
        date_str = input(prompt)
        try:
            # Parse date in YYYY-MM-DD format
            return datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            print("✗ Invalid date format. Please use YYYY-MM-DD (e.g., 2023-09-01)")


def run_demo(manager: StudentManager):
    # Demonstrates all CRUD operations in sequence
    # This is useful for the video demonstration
    print("\n" + "="*60)
    print("     RUNNING DEMONSTRATION OF ALL FUNCTIONS")
    print("="*60)

    input("\nPress Enter to view all students (getAllStudents)...")

    # Function 1: Get All Students
    print("\n--- Function 1: getAllStudents() ---")
    manager.getAllStudents()

    input("\nPress Enter to add a new student (addStudent)...")

    # Function 2: Add Student
    print("\n--- Function 2: addStudent() ---")
    print("Adding: Alice Johnson, alice.johnson@example.com, 2023-09-03")
    manager.addStudent(
        first_name="Alice",
        last_name="Johnson",
        email="alice.johnson@example.com",
        enrollment_date=date(2023, 9, 3)
    )

    input("\nPress Enter to view updated student list...")
    manager.getAllStudents()

    input("\nPress Enter to update a student email (updateStudentEmail)...")

    # Function 3: Update Student Email
    print("\n--- Function 3: updateStudentEmail() ---")
    print("Updating student ID 1's email to john.doe.updated@example.com")
    manager.updateStudentEmail(1, "john.doe.updated@example.com")

    input("\nPress Enter to view updated student list...")
    manager.getAllStudents()

    input("\nPress Enter to delete a student (deleteStudent)...")

    # Function 4: Delete Student
    print("\n--- Function 4: deleteStudent() ---")
    print("Deleting student ID 3 (Jim Beam)")
    manager.deleteStudent(3)

    input("\nPress Enter to view final student list...")
    manager.getAllStudents()

    print("\n" + "="*60)
    print("     DEMONSTRATION COMPLETE")
    print("="*60)


def main():
    # Main application entry point
    # Establishes database connection and provides interactive menu
    print("\n" + "="*60)
    print("Initializing Student Database Management System...")
    print("="*60)

    # Establish database connection
    db = get_database_connection()

    if not db:
        print("\n✗ Failed to connect to database. Exiting.")
        print("Please check your database credentials in database_connection.py")
        return

    # Test the connection
    if not db.test_connection():
        print("\n✗ Database connection test failed. Exiting.")
        db.disconnect()
        return

    # Create StudentManager instance
    manager = StudentManager(db)

    # Main application loop
    while True:
        print_menu()

        try:
            choice = input("\nEnter your choice (0-5): ").strip()

            if choice == "0":
                # Exit application
                print("\n" + "="*60)
                print("Closing database connection...")
                db.disconnect()
                print("Thank you for using Student Database Management System!")
                print("="*60 + "\n")
                break

            elif choice == "1":
                # Function 1: Get All Students
                print("\n--- Executing: getAllStudents() ---")
                manager.getAllStudents()

            elif choice == "2":
                # Function 2: Add Student
                print("\n--- Executing: addStudent() ---")
                print("Enter student information:")

                first_name = input("First Name: ").strip()
                last_name = input("Last Name: ").strip()
                email = input("Email: ").strip()
                enrollment_date = get_date_input(
                    "Enrollment Date (YYYY-MM-DD): ")

                manager.addStudent(first_name, last_name,
                                   email, enrollment_date)

            elif choice == "3":
                # Function 3: Update Student Email
                print("\n--- Executing: updateStudentEmail() ---")

                # First show all students so user can see IDs
                manager.getAllStudents()

                try:
                    student_id = int(
                        input("Enter Student ID to update: ").strip())
                    new_email = input("Enter new email: ").strip()

                    manager.updateStudentEmail(student_id, new_email)
                except ValueError:
                    print("\n✗ Invalid Student ID. Please enter a number.\n")

            elif choice == "4":
                # Function 4: Delete Student
                print("\n--- Executing: deleteStudent() ---")

                # First show all students so user can see IDs
                manager.getAllStudents()

                try:
                    student_id = int(
                        input("Enter Student ID to delete: ").strip())

                    # Ask for confirmation
                    confirmation = input(
                        f"Are you sure you want to delete student ID {student_id}? (yes/no): ").strip().lower()

                    if confirmation == "yes":
                        manager.deleteStudent(student_id)
                    else:
                        print("\n⚠ Deletion cancelled.\n")
                except ValueError:
                    print("\n✗ Invalid Student ID. Please enter a number.\n")

            elif choice == "5":
                # Option 5: Run full demonstration of all functions
                run_demo(manager)

            else:
                print("\n✗ Invalid choice. Please enter a number between 0 and 5.\n")

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n\n⚠ Application interrupted by user.")
            db.disconnect()
            break
        except Exception as e:
            print(f"\n✗ An unexpected error occurred: {e}\n")


# Entry point when script is run directly
if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n✗ Fatal error: {e}")
        print("Application terminated.\n")
