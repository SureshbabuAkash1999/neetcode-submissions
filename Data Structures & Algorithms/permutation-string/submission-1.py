class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        char_frequency = [0] * 26
        compare_values = [0] * 26
        for value in s1:
            index = ord(value) - ord('a')
            char_frequency[index] += 1
        for right in range(len(s2)):
            index = ord(s2[right]) - ord('a')
            compare_values[index]+=1
            if (right-left+1)>len(s1):
                left_index = ord(s2[left])-ord('a')
                compare_values[left_index]-=1
                left+=1
            if compare_values == char_frequency:
                return True
        return False