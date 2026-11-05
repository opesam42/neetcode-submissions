class Solution:
    def firstUniqChar(self, s: str) -> int:
        char_freq = {}

        # for char in s:
        #     if char in char_freq:
        #         char_freq[char] = 1
        #     else:
        #         char_freq[char] += 1

        for i in range(len(s)):
            char = s[i]
            if char not in char_freq:
                char_freq[char] = 1
            else:
                char_freq[char] = char_freq[char] + 1

        print(char_freq)
        
        for i in range(len(s)):
            char = s[i]
            if char_freq[char] == 1:
                return i
        
        return -1

        

        