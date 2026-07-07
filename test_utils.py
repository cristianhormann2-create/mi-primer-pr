import unittest

from utils import add, is_palindrome, reverse_string, subtract


class TestUtils(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(0, 5), -5)

    def test_is_palindrome(self):
        self.assertTrue(is_palindrome("ana"))
        self.assertTrue(is_palindrome("A man a plan a canal Panama"))
        self.assertFalse(is_palindrome("hello"))

    def test_reverse_string(self):
        self.assertEqual(reverse_string("hola"), "aloh")
        self.assertEqual(reverse_string(""), "")


if __name__ == "__main__":
    unittest.main()
