# Warden Guo
# 101237545
# This module contains all CRUD operations for the students table

from typing import List, Tuple, Optional
from datetime import date
from psycopg2 import Error  # type: ignore
from psycopg2.extensions import cursor as CursorType, connection as ConnectionType  # type: ignore
from database_connection import DatabaseConnection


class StudentManager:
    # Manages CRUD operations for the students table

    def __init__(self, db_connection: DatabaseConnection):
        # Initialize StudentManager with a database connection
        self.db = db_connection
        self.connection: ConnectionType = db_connection.get_connection()  # Type hint fix
        self.cursor: CursorType = db_connection.get_cursor()  # Type hint fix

    def getAllStudents(self) -> List[Tuple]:
        # Retrieves and displays all records from the students table
        try:
            # SQL query to retrieve all students ordered by ID
            query = """
                SELECT student_id, first_name, last_name, email, enrollment_date
                FROM students
                ORDER BY student_id;
            """

            # Execute the query
            self.cursor.execute(query)

            # Fetch all results
            students = self.cursor.fetchall()

            # Display results in formatted table
            if students:
                print("\n" + "="*80)
                print("ALL STUDENTS")
                print("="*80)
                print(
                    f"{'ID':<5} {'First Name':<15} {'Last Name':<15} {'Email':<30} {'Enrollment Date':<15}")
                print("-"*80)

                for student in students:
                    student_id, first_name, last_name, email, enrollment_date = student
                    print(
                        f"{student_id:<5} {first_name:<15} {last_name:<15} {email:<30} {enrollment_date}")

                print("-"*80)
                print(f"Total students: {len(students)}")
                print("="*80 + "\n")
            else:
                print("\n⚠ No students found in the database.\n")

            return students

        except Error as e:
            print(f"\n✗ Error retrieving students: {e}\n")
            return []

    def addStudent(self, first_name: str, last_name: str,
                   email: str, enrollment_date: date) -> bool:
        # Inserts a new student record into the students table
        # Uses parameterized query to prevent SQL injection
        try:
            # Validate input - ensure required fields are not empty
            if not first_name or not last_name or not email:
                print("\n✗ Error: First name, last name, and email are required.\n")
                return False

            # SQL query with placeholders (PreparedStatement pattern)
            query = """
                INSERT INTO students (first_name, last_name, email, enrollment_date)
                VALUES (%s, %s, %s, %s)
                RETURNING student_id;
            """

            # Execute parameterized query with values
            self.cursor.execute(
                query, (first_name, last_name, email, enrollment_date))

            # Get the newly created student_id
            result = self.cursor.fetchone()
            if result:
                new_student_id = result[0]
            else:
                print("\n✗ Error: Failed to retrieve new student ID.\n")
                return False

            # Commit the transaction to save changes
            self.connection.commit()

            print(f"\n✓ Successfully added student with ID: {new_student_id}")
            print(f"   Name: {first_name} {last_name}")
            print(f"   Email: {email}")
            print(f"   Enrollment Date: {enrollment_date}\n")

            return True

        except Error as e:
            # Rollback transaction on error to undo changes
            self.connection.rollback()

            # Check for specific error types and provide helpful messages
            if "unique constraint" in str(e).lower() or "duplicate key" in str(e).lower():
                print(
                    f"\n✗ Error: Email '{email}' already exists in the database.\n")
            elif "not-null constraint" in str(e).lower():
                print(f"\n✗ Error: Required field is missing.\n")
            else:
                print(f"\n✗ Error adding student: {e}\n")

            return False

    def updateStudentEmail(self, student_id: int, new_email: str) -> bool:
        # Updates the email address for a student with the specified student_id
        # Checks for email uniqueness and student existence
        try:
            # Validate input
            if not new_email:
                print("\n✗ Error: New email cannot be empty.\n")
                return False

            # First, check if student exists and get current info
            check_query = "SELECT first_name, last_name, email FROM students WHERE student_id = %s;"
            self.cursor.execute(check_query, (student_id,))
            student = self.cursor.fetchone()

            if not student:
                print(f"\n✗ Error: Student with ID {student_id} not found.\n")
                return False

            old_first_name, old_last_name, old_email = student

            # Check if new email is the same as current email
            if old_email == new_email:
                print(
                    f"\n⚠ Warning: Email is already set to '{new_email}'. No update needed.\n")
                return True

            # SQL query to update email using parameterized query
            update_query = """
                UPDATE students
                SET email = %s
                WHERE student_id = %s;
            """

            # Execute parameterized update
            self.cursor.execute(update_query, (new_email, student_id))

            # Commit the transaction
            self.connection.commit()

            print(
                f"\n✓ Successfully updated email for student ID: {student_id}")
            print(f"   Name: {old_first_name} {old_last_name}")
            print(f"   Old Email: {old_email}")
            print(f"   New Email: {new_email}\n")

            return True

        except Error as e:
            # Rollback transaction on error
            self.connection.rollback()

            # Check for unique constraint violation
            if "unique constraint" in str(e).lower() or "duplicate key" in str(e).lower():
                print(
                    f"\n✗ Error: Email '{new_email}' is already in use by another student.\n")
            else:
                print(f"\n✗ Error updating student email: {e}\n")

            return False

    def deleteStudent(self, student_id: int) -> bool:
        # Deletes the record of the student with the specified student_id
        # Verifies student exists before deletion
        try:
            # First, check if student exists and get their info
            check_query = "SELECT first_name, last_name, email FROM students WHERE student_id = %s;"
            self.cursor.execute(check_query, (student_id,))
            student = self.cursor.fetchone()

            if not student:
                print(f"\n✗ Error: Student with ID {student_id} not found.\n")
                return False

            first_name, last_name, email = student

            # SQL query to delete student using parameterized query
            delete_query = "DELETE FROM students WHERE student_id = %s;"

            # Execute parameterized delete
            self.cursor.execute(delete_query, (student_id,))

            # Commit the transaction
            self.connection.commit()

            print(f"\n✓ Successfully deleted student ID: {student_id}")
            print(f"   Name: {first_name} {last_name}")
            print(f"   Email: {email}\n")

            return True

        except Error as e:
            # Rollback transaction on error
            self.connection.rollback()
            print(f"\n✗ Error deleting student: {e}\n")
            return False

    def get_student_by_id(self, student_id: int) -> Optional[Tuple]:
        # Helper function to retrieve a single student by ID
        try:
            query = "SELECT * FROM students WHERE student_id = %s;"
            self.cursor.execute(query, (student_id,))
            return self.cursor.fetchone()
        except Error as e:
            print(f"✗ Error retrieving student: {e}")
            return None

    def get_student_count(self) -> int:
        # Helper function to get total number of students
        try:
            query = "SELECT COUNT(*) FROM students;"
            self.cursor.execute(query)
            result = self.cursor.fetchone()
            if result:
                count = result[0]
                return count
            return 0
        except Error as e:
            print(f"✗ Error counting students: {e}")
            return 0
