class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # since A unicode number is 65
        base = 97
        anagram_hash: dict = {}
        for word in strs:
            freq_arr = [0] * 26
            for char in word:
                freq_arr[ord(char) - base] += 1
        
            key = tuple(freq_arr)
            if key not in anagram_hash:
                anagram_hash[key]:list = [word]
            else:
                anagram_hash[key].append(word)
        
        return list(anagram_hash.values())

