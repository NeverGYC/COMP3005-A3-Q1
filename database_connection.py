# Warden Guo
# 101237545
# This module handles PostgreSQL database connections

import psycopg2
from psycopg2 import Error
from psycopg2.extensions import cursor as CursorType, connection as ConnectionType
from typing import Optional


class DatabaseConnection:
    # Manages database connections for the student management system

    def __init__(self, host: str = "localhost",
                 port: int = 5432,
                 database: str = "comp3005_a3",
                 user: str = "postgres",
                 password: str = "password"):
        # Initialize database connection parameters
        self.host = host
        self.port = port
        self.database = database
        self.user = user
        self.password = password
        self.connection: Optional[ConnectionType] = None
        self.cursor: Optional[CursorType] = None

    def connect(self) -> bool:
        # Establish connection to PostgreSQL database
        try:
            # Attempt to connect using provided credentials
            self.connection = psycopg2.connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password
            )

            # Create cursor for executing queries
            self.cursor = self.connection.cursor()

            print("✓ Successfully connected to PostgreSQL database")
            return True

        except Error as e:
            print(f"✗ Error connecting to PostgreSQL database: {e}")
            return False

    def disconnect(self):
        # Close database connection and cursor
        try:
            if self.cursor:
                self.cursor.close()
            if self.connection:
                self.connection.close()
            print("✓ Database connection closed")
        except Error as e:
            print(f"✗ Error closing connection: {e}")

    def get_connection(self) -> ConnectionType:
        # Return the active database connection
        if self.connection is None:
            raise RuntimeError(
                "Database connection not established. Call connect() first.")
        return self.connection

    def get_cursor(self) -> CursorType:
        # Return the active database cursor
        if self.cursor is None:
            raise RuntimeError(
                "Database cursor not available. Call connect() first.")
        return self.cursor

    def test_connection(self) -> bool:
        # Test the database connection with a simple query
        try:
            if not self.cursor:
                print("✗ No active cursor available")
                return False

            # Execute test query to get PostgreSQL version
            self.cursor.execute("SELECT version();")
            result = self.cursor.fetchone()
            if result:
                db_version = result[0]
                print(f"✓ Connected to: {db_version}")
                return True
            return False

        except Error as e:
            print(f"✗ Connection test failed: {e}")
            return False


def get_database_connection() -> Optional[DatabaseConnection]:
    # Factory function to create and test a database connection

    db = DatabaseConnection(
        host="localhost",
        port=5432,
        database="comp3005_a3",
        user="postgres",
        password="your_password_here"  # change this to the real password
    )

    # Attempt to connect
    if db.connect():
        return db
    return None
