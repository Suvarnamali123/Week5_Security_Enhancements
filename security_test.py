import unittest
from secure_app import (
    validate_name,
    validate_email,
    validate_marks,
    hash_password
)


class SecurityTests(unittest.TestCase):

    def test_valid_name(self):
        self.assertTrue(validate_name("Rahul Sharma"))

    def test_invalid_name(self):
        self.assertFalse(validate_name("12345"))

    def test_sql_injection_name(self):
        self.assertFalse(validate_name("' OR '1'='1"))

    def test_valid_email(self):
        self.assertTrue(validate_email("rahul@gmail.com"))

    def test_invalid_email(self):
        self.assertFalse(validate_email("rahul"))

    def test_valid_marks(self):
        self.assertTrue(validate_marks("85"))

    def test_invalid_marks(self):
        self.assertFalse(validate_marks("150"))

    def test_negative_marks(self):
        self.assertFalse(validate_marks("-10"))

    def test_password_hashing(self):
        password_hash = hash_password("Password123")
        self.assertNotEqual(password_hash, "Password123")
        self.assertIn(":", password_hash)


if __name__ == "__main__":
    unittest.main()