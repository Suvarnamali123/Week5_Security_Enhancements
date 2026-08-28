import sqlite3
import hashlib


DATABASE = "students.db"


def create_database():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            marks INTEGER
        )
    """)

    conn.commit()
    conn.close()


def add_student(name, email, marks):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Vulnerable to SQL injection
    query = f"""
        INSERT INTO students (name, email, marks)
        VALUES ('{name}', '{email}', {marks})
    """

    cursor.execute(query)
    conn.commit()
    conn.close()


def search_student(name):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Vulnerable to SQL injection
    query = f"SELECT * FROM students WHERE name = '{name}'"

    cursor.execute(query)
    results = cursor.fetchall()

    conn.close()
    return results


def hash_password(password):
    # Simple hashing without salt
    return hashlib.sha256(password.encode()).hexdigest()


def main():
    create_database()

    print("Student Record Manager")
    print("----------------------")

    name = input("Enter student name: ")
    email = input("Enter email: ")
    marks = input("Enter marks: ")

    try:
        add_student(name, email, marks)
        print("Student added successfully.")

        print("\nSearch Student")
        search_name = input("Enter student name to search: ")

        results = search_student(search_name)

        for student in results:
            print(student)

    except Exception as error:
        # Vulnerability: exposing internal error details
        print("Error:", error)


if __name__ == "__main__":
    main()