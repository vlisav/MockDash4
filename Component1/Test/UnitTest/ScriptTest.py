import unittest

def sanitize(text):
    return text.strip().lower()

class TestSanitize(unittest.TestCase):
    def test_sanitize(self):
        self.assertEqual(sanitize("  Hello "), "hello")

if __name__ == '__main__':
    unittest.main()
