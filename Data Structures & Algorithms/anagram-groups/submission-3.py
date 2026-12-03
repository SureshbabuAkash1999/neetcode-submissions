
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict_words = {}
        for word in strs:
            str_sorted = "".join(sorted(word))
            if str_sorted not in dict_words:
                dict_words[str_sorted] = []
            dict_words[str_sorted].append(word)
        return list(dict_words.values())
