from group_anagrams import Solution


def normalise(groups):
    return sorted(sorted(g) for g in groups)


def test_example():
    out = Solution().groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert normalise(out) == normalise([["bat"], ["nat", "tan"], ["ate", "eat", "tea"]])


def test_empty_string_and_single():
    assert normalise(Solution().groupAnagrams([""])) == [[""]]
    assert normalise(Solution().groupAnagrams(["a"])) == [["a"]]


def test_duplicates_stay():
    assert normalise(Solution().groupAnagrams(["ab", "ba", "ab"])) == [["ab", "ab", "ba"]]


def test_same_letters_different_counts_are_not_anagrams():
    assert normalise(Solution().groupAnagrams(["aab", "abb"])) == [["aab"], ["abb"]]


def test_large_input_is_fast():
    words = ["".join(sorted("listen")), "silent", "enlist"] * 20_000
    assert len(Solution().groupAnagrams(words)) == 1
