1. Project Title

Security Enhancements in Python Applications

2. Introduction

This security audit was performed on a Python-based Student Record
Manager application. The purpose was to identify common security
weaknesses in the original application and implement practical security
controls in an improved version.

The review focused on user input, database operations, sensitive
information, error handling, and application logging. After identifying
weaknesses, a secure version was developed and tested.

3. Application Description

The application stores and searches student information such as student
name, email address, and marks. SQLite is used as the database.

The project contains:

insecure_app.py - original implementation

secure_app.py - security-enhanced implementation

security_test.py - automated tests

4. Vulnerabilities Identified

4.1 Missing or Weak Input Validation

Risk: User-controlled values may contain invalid or unexpected data.

Example: A user could enter numbers as a student name or marks
outside the valid 0-100 range.

Impact: Invalid records, unexpected application behavior, and
reliability/security issues.

Fix: Validation functions were added for student names, email
addresses, and marks.

Result: Invalid input such as numeric name 1234 is rejected.

4.2 SQL Injection Risk

Risk: Unsafe construction of SQL statements from user input can
allow an attacker to alter a database query.

Impact: Depending on the application, an attacker could attempt to
read, modify, or delete database information.

Fix: Parameterized SQL queries are used so user input is treated as
data rather than SQL commands.

Result: Database operations are protected against the SQL injection
pattern addressed by this fix.

4.3 Plain-Text Password Storage Risk

Risk: Storing passwords directly is unsafe because a database
compromise could expose the original passwords.

Impact: Exposed passwords could potentially be reused elsewhere.

Fix: Password hashing is used so the original password is not stored
directly.

Result: Password values are represented by a one-way hash rather
than plain text.

4.4 Excessive Error Information

Risk: Detailed internal errors may reveal implementation or database
information.

Impact: Information leakage can help an attacker understand the
application.

Fix: Controlled error handling and user-friendly messages were
introduced.

Result: The application avoids unnecessarily exposing internal
details.

4.5 Lack of Security Logging

Risk: Without logs, suspicious or unexpected activity can be
difficult to investigate.

Impact: Security incidents may be harder to detect and troubleshoot.

Fix: Security-related events are recorded in security.log.

Result: The application has a basic audit trail for relevant events.

5. Security Controls Implemented

Security Area

Improvement

Input validation

Validation for name, email and marks

SQL security

Parameterized queries

Password security

Password hashing

Error handling

Controlled error messages

Logging

Security event logging

Testing

Automated security tests

6. Testing and Validation

Automated Testing

The file security_test.py was executed successfully.

Test result:

Tests run: 9

Failures: 0

Errors: 0

Status: OK

This confirms that the implemented validation and security-related
functions passed the project's automated tests.

Manual Testing

Invalid input was tested manually. When 1234 was entered as a student
name, the secure application rejected it and displayed:

Invalid name. Use letters and spaces only.

This confirms that input validation is active.

7. Before and After Comparison

Original Application

The original version was used as the baseline for the security review.
It demonstrates input and database handling that can be improved through
secure coding practices.

Secure Application

The improved version introduces:

Stronger input validation

Parameterized database queries

Password hashing

Controlled error handling

Security logging

Automated security tests

8. Risk Reduction

The implemented controls reduce the risk of:

Invalid or malicious input

SQL injection

Exposure of plain-text passwords

Unnecessary information disclosure

Difficulty investigating application events

The secure version preserves the main student-record functionality while
improving its security posture.

9. Conclusion

The Week 5 task successfully demonstrated a practical security review
and hardening process for a Python application. Security weaknesses were
identified, appropriate fixes were implemented, and the improved
application was validated using automated and manual tests.

The final application demonstrates important secure coding principles
including input validation, parameterized SQL queries, password hashing,
controlled error handling, logging, and automated testing.

10. Files Included

insecure_app.py

secure_app.py

security_test.py

security_audit_report.md

README.md

requirements.txt

students.db

secure_students.db

security.log