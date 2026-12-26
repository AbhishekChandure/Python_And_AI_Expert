class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        try:
            dictionary = dict()
            for item in strs:
                sorted_item = "".join(sorted(item))
                if sorted_item in dictionary.keys():
                    dictionary[sorted_item].append(item)
                else:
                    dictionary["".join(sorted(item))] = [item]

            values_list = list(dictionary.values())
            return values_list
        except Exception as e:
            print(e)
