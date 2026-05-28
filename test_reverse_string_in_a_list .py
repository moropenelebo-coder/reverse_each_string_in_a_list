import unittest
from reverse_string_in_a_list import reverse_string


class TestReverseString(unittest.TestCase):

    # Test normal words
    def test_normal_words(self):
        self.assertEqual(
            reverse_string(["lebo", "karabo"]),
            ["obel", "obarak"]
        )

    # Test empty list
    def test_empty_list(self):
        self.assertEqual(reverse_string([]), [])

    # Test empty string
    def test_empty_string(self):
        self.assertEqual(
            reverse_string([""]),
            [""]
        )

    # Test single character words
    def test_single_character(self):
        self.assertEqual(
            reverse_string(["a", "b", "c"]),
            ["a", "b", "c"]
        )

    # Test mixed words
    def test_multiple_words(self):
        self.assertEqual(
            reverse_string(["python", "java"]),
            ["nohtyp", "avaj"]
        )


if __name__ == "__main__":
    unittest.main()