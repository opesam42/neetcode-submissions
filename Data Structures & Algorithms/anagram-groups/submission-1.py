class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_hash: dict = {}
        for word in strs:
            key: list = sorted(word)
            key: str = "".join(key)

            if key not in anagram_hash:
                anagram_hash[key] = [word]
            else:
                anagram_hash[key].append(word)

        return list(anagram_hash.values())
        # result: List[List[str]] = []
        # for group in anagram_hash.values():
        #     result.append(group)
        
        # return result