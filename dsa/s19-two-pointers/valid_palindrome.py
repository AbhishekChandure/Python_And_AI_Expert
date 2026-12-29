class Solution:
    def isPalindrome(self, s: str) -> bool:
        result = "".join(char for char in s if char.isalnum()).lower()
        if result == "".join(list(result)[::-1]):
            return True
        else:
            return False
