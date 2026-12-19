import re
import unittest


class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_alnum = re.sub(r'[^a-zA-Z0-9]', '', s.lower())

        rev_clean_text = list(clean_alnum)[::-1]

        return list(clean_alnum) == rev_clean_text


class TestPalindrome(unittest.TestCase):

    def setUp(self):
        self.str_1 = "A man, a plan, a canal: Panama"
        self.str_2 = "race a car"
        self.test_class = Solution()

    def test_palindrome(self):
        self.assertEqual(self.test_class.isPalindrome(self.str_1), True)
        self.assertEqual(self.test_class.isPalindrome(self.str_2), False)

        print("Test cases succeeded")


if __name__ == "__main__":
    unittest.main()
