# COMP3005 Assignment 3 Q1 - Video Demonstration

Student Name: Warden Guo
Student ID: 101237545

Video Link: https://youtu.be/gKjQoY1yqIk

Platform: YouTube
Date Recorded: November 9, 2025

### Update the database connection settings in `database_connection.py`:
```python   
    db = DatabaseConnection(
        host="localhost",       # Default PostgreSQL host
        port=5432,             # Default PostgreSQL port
        database="comp3005_a3", # Database name (must match)
        user="postgres",        # Your PostgreSQL username
        password="YOUR_PASSWORD" # Your PostgreSQL password
    )

### Step 1: Create Database

Open pgAdmin 4 and create a new database:

1. In pgAdmin 4, right-click on **"Databases"**
2. Select "Create" → "Database..."
3. Enter Database name: `comp3005_a3`
4. Click "Save"

### Step 2: Run Database Schema

1. In pgAdmin 4, click on the `comp3005_a3` database to select it
2. Click "Tools" → "Query Tool"
3. In the Query Tool, click the "Open File" icon
4. Navigate to and select `schema.sql` from the project directory
5. Click the "Execute/Run" button
6. You should see: `Query returned successfully`

Description:
This video demonstrates all four CRUD operations for the student
database management system:

1. getAllStudents() - Display all student records
2. addStudent() - Insert new student with validation
3. updateStudentEmail() - Update student email
4. deleteStudent() - Delete student record

All operations are verified in pgAdmin showing database changes.