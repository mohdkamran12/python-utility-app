import unittest

from utility_app.password_generator import PasswordError, generate_password


class PasswordGeneratorTests(unittest.TestCase):
    def test_password_length(self):
        password = generate_password(12)
        self.assertEqual(len(password), 12)

    def test_password_rejects_short_length(self):
        with self.assertRaises(PasswordError):
            generate_password(3)


if __name__ == "__main__":
    unittest.main()
