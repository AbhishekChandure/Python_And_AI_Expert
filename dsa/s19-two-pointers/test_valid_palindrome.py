from valid_palindrome import Solution


def test_examples():
    s = Solution()
    assert s.isPalindrome("A man, a plan, a canal: Panama") is True
    assert s.isPalindrome("race a car") is False


def test_edge_cases():
    s = Solution()
    assert s.isPalindrome(" ") is True
    assert s.isPalindrome("0P") is False
    assert s.isPalindrome(".,a,.") is True
    assert s.isPalindrome("ab_a") is True
