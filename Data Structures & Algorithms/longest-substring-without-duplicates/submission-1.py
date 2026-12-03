class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        max_size = 0
        last_seen = set()
        for right in range(len(s)):
            char = s[right]
            while char in last_seen:
                last_seen.remove(s[left])
                left+=1
            last_seen.add(char)
            size = right-left+1
            max_size = max(size, max_size)
        return max_size