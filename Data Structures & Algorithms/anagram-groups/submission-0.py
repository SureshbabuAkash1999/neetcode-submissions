class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict_words = {}
        output = []
        for str in strs:
            str_sorted = "".join(sorted(str))
            if str_sorted not in dict_words:
                dict_words[str_sorted] = [str]
            else:
                temp = dict_words[str_sorted]
                temp.append(str)
                dict_words[str_sorted] = temp
        for value in dict_words.values():
            output.append(value)
        return output