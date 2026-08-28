import sqlite3
import hashlib
import secrets
import re
import logging


DATABASE = "secure_students.db"

logging.basicConfig(
    filename="security.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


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


def validate_name(name):
    return bool(re.fullmatch(r"[A-Za-z ]{2,50}", name))


def validate_email(email):
    return bool(
        re.fullmatch(
            r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$",
            email
        )
    )


def validate_marks(marks):
    return marks.isdigit() and 0 <= int(marks) <= 100


def add_student(name, email, marks):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Secure parameterized query
    query = """
        INSERT INTO students (name, email, marks)
        VALUES (?, ?, ?)
    """

    cursor.execute(query, (name, email, marks))

    conn.commit()
    conn.close()

    logging.info("Student record added successfully.")


def search_student(name):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Secure parameterized query
    query = "SELECT * FROM students WHERE name = ?"

    cursor.execute(query, (name,))
    results = cursor.fetchall()

    conn.close()

    logging.info("Student search performed.")
    return results


def hash_password(password):
    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        100000
    )

    return salt.hex() + ":" + password_hash.hex()


def main():
    create_database()

    print("Secure Student Record Manager")
    print("-----------------------------")

    name = input("Enter student name: ").strip()
    email = input("Enter email: ").strip()
    marks = input("Enter marks (0-100): ").strip()

    if not validate_name(name):
        print("Invalid name. Use letters and spaces only.")
        logging.warning("Invalid student name entered.")
        return

    if not validate_email(email):
        print("Invalid email address.")
        logging.warning("Invalid email entered.")
        return

    if not validate_marks(marks):
        print("Invalid marks. Enter a number between 0 and 100.")
        logging.warning("Invalid marks entered.")
        return

    try:
        add_student(name, email, int(marks))
        print("Student added successfully.")

        print("\nSearch Student")
        search_name = input("Enter student name to search: ").strip()

        if not validate_name(search_name):
            print("Invalid search name.")
            return

        results = search_student(search_name)

        if results:
            for student in results:
                print(student)
        else:
            print("No student found.")

    except sqlite3.Error:
        print("A database error occurred. Please try again.")
        logging.exception("Database error occurred.")

    except Exception:
        print("An unexpected error occurred.")
        logging.exception("Unexpected application error.")


if __name__ == "__main__":
    main()