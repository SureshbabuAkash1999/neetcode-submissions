class Solution:
    def lengthOfLongestSubstring(self, s:str) -> int:
        left = 0
        max_size = 0
        last_seen = {}
        for right in range(len(s)):
            char = s[right]
            while char in last_seen and left<=last_seen[char]:
                left = last_seen[char]+1
                # last_seen[char] = right
            size = right-left+1
            max_size = max(size, max_size)
            last_seen[char] = right
        return max_size