class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map: dict = {} #map number to it frequency

        for num in nums:
            if num not in freq_map:
                freq_map[num] = 1
            else:
                freq_map[num] += 1
        
        
        # sort dictionary
        ranked = sorted(freq_map, key=freq_map.get, reverse=True)
        return ranked[:k]