class Solution:
    def minWindow(self, s: str, t: str) -> str:
        frequency = {}
        left = 0
        char_count = 0
        min_length = float("inf")
        min_string = ""
        for char in t:
            frequency[char] = frequency.get(char, 0)+1
        for right in range(len(s)):
            if s[right] in frequency:
                if frequency[s[right]]>0:
                    char_count+=1
                frequency[s[right]]-=1
            while char_count>=len(t):
                if (right-left+1)<min_length:
                    min_string = s[left:right+1]
                    min_length = len(min_string)
                if s[left] in frequency:
                    frequency[s[left]]+=1
                    if frequency[s[left]]>0:
                        char_count-=1                   
                left+=1
        return min_string