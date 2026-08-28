Project Overview

This project was developed for Week 5 of the Python internship. The
objective is to identify common security weaknesses in a Python Student
Record Manager and improve the application using secure coding
practices.

The project contains an original version and a security-enhanced
version. The secure version applies input validation, parameterized SQL
queries, password hashing, controlled error handling, security logging,
and automated testing.

Project Objectives

Identify common vulnerabilities in a Python application.

Compare insecure and secure implementations.

Validate user input before processing it.

Protect sensitive password values using hashing.

Reduce SQL injection risk using parameterized queries.

Record security-related events using logging.

Verify security controls with automated tests.

Project Files

insecure_app.py - Original application used for the security review.

secure_app.py - Security-enhanced application.

security_test.py - Automated security and validation tests.

security_audit_report.md - Detailed security audit report.

requirements.txt - Project dependency information.

students.db - Original/sample SQLite database.

secure_students.db - Database used by the secure application.

security.log - Security-related application log.

Security Enhancements

1. Input Validation

The secure application validates student names, email addresses, and
marks before accepting them. Invalid values are rejected instead of
being processed.

For example:

Numeric-only names are rejected.

Marks outside 0-100 are rejected.

Invalid email formats are rejected.

2. SQL Injection Protection

The secure application uses parameterized SQL queries instead of
directly combining user input with SQL statements. This helps prevent
SQL injection.

3. Password Protection

Password values are not stored directly as plain text. Password hashing
is used to create a one-way representation.

4. Error Handling

The secure application provides controlled error messages and avoids
unnecessarily exposing internal implementation details.

5. Security Logging

Security-related events are recorded in security.log to support
monitoring and troubleshooting.

6. Automated Security Testing

security_test.py checks the validation and security functions. The
current test run completed successfully with 9 tests passing and
status OK.

How to Run

Run the secure application:

python secure_app.py

Run the security tests:

python security_test.py

Testing Result

The automated security test suite completed successfully:

Tests run: 9

Failures: 0

Errors: 0

Status: OK

Manual testing also confirmed that invalid input is rejected. For
example, entering 1234 as a student name produced the validation
message: Invalid name. Use letters and spaces only.

Conclusion

The project demonstrates how a basic Python application can be hardened
through secure coding practices. The secure version maintains the core
student-record functionality while reducing common security risks such
as invalid input, SQL injection, weak password storage, and unnecessary
information exposure.