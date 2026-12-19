"""
242. Valid Anagram

Given two strings s and t, return true if t is an anagram of s,
and false otherwise.

"""

import unittest


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_list = list(s)
        t_list = list(t)
        if len(s_list)==len(t_list):
            for i in s_list:
                if i in t_list:
                    t_list.remove(i)
            if t_list == []:
                return True
            else:
                return False
        else:
            return False


class TestAnagram(unittest.TestCase,Solution):

    # Runs before each test method
    def setUp(self):
        self.s_1 = "anagram"
        self.t_1 = "nagaram"
        self.s_2 = "abhishek"
        self.t_2 = "kehsihba"
        self.test_class = Solution()

    # Test normal behavior
    def test_duplicate(self):
        self.assertEqual(self.test_class.isAnagram(self.s_1,self.t_1),True)
        self.assertEqual(self.test_class.isAnagram(self.s_2,self.t_2),True)
        print("test cases successed")


if __name__ == "__main__":
    unittest.main()
