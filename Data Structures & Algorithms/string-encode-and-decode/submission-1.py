class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for word in strs:
            encoded_string=encoded_string+str(len(word))+"#"+word
        return encoded_string
    def decode(self, s: str) -> List[str]:
        current_char = 0
        result = []
        while current_char<len(s):
            pointer = current_char
            while s[current_char] != "#":
                current_char+=1
            length = int(s[pointer:current_char])
            print(length)
            value = s[current_char+1:current_char+length+1]
            result.append(value)
            current_char = current_char+length+1
        return result