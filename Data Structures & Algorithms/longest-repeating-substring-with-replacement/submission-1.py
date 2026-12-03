class Solution:
    def characterReplacement(self, s: str, k:int) -> int:
        left = 0
        char_count = {}
        max_count = 0
        for right in range(len(s)):
            char_count[s[right]] = char_count.get(s[right],0)+1
            max_char_count = max(char_count.values())
            replacement = (right-left+1)-max_char_count
            while replacement>k:
                char_count[s[left]]-=1
                left+=1
                max_char_count = max(char_count.values())
                replacement=(right-left+1)-max_char_count
            max_count = max(max_count,(right-left+1))
        return max_count