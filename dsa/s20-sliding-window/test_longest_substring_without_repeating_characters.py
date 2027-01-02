from longest_substring_without_repeating_characters import Solution


def test_examples():
    s = Solution()
    assert s.lengthOfLongestSubstring("abcabcbb") == 3
    assert s.lengthOfLongestSubstring("bbbbb") == 1
    assert s.lengthOfLongestSubstring("pwwkew") == 3
    assert s.lengthOfLongestSubstring("") == 0
    assert s.lengthOfLongestSubstring("abba") == 2
    assert s.lengthOfLongestSubstring(" ") == 1


def test_large():
    text = "abcdefghij" * 10_000
    assert Solution().lengthOfLongestSubstring(text) == 10
