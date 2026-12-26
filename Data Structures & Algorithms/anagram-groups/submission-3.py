class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_hash: dict = {}
        for word in strs:
            freq_arr: list = [0] * 26
            for char in word:
                freq_arr[ord(char) - ord('a')] += 1
        
            key: tuple = tuple(freq_arr)
            if key not in anagram_hash:
                anagram_hash[key]:list = [word]
            else:
                anagram_hash[key].append(word)
        
        return list(anagram_hash.values())

