import unittest

from textutil import is_pangram


class IsPangramTest(unittest.TestCase):
    def test_empty(self):
        self.assertFalse(is_pangram(""))

    def test_classic_pangram(self):
        self.assertTrue(is_pangram("The quick brown fox jumps over the lazy dog"))

    def test_ignores_case(self):
        self.assertTrue(is_pangram("THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG"))

    def test_missing_one_letter(self):
        # No 'g' anywhere.
        self.assertFalse(is_pangram("The quick brown fox jumps over the lazy do"))

    def test_digits_and_punctuation_do_not_count(self):
        self.assertFalse(is_pangram("1234567890 !?,.;:-"))
        self.assertFalse(is_pangram("The quick brown fox jumps over the lazy 9og!"))

    def test_non_ascii_letters_do_not_count(self):
        # KELVIN SIGN (U+212A) is not the ASCII letter k.
        self.assertFalse(is_pangram("The quicK brown fox jumps over the lazy dog"))
        # o with diaeresis does not stand in for the missing 'd'.
        self.assertFalse(is_pangram("The quick brown fox jumps over the lazy öog"))


if __name__ == "__main__":
    unittest.main()
