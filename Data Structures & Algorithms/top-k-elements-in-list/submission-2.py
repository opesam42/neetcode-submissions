class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map: dict = {} #map number to it frequency
        bucket_list = [ [] for _ in range(len(nums)+1) ]
        k_top: list = []

        for num in nums:    # O(n)
            if num not in freq_map:
                freq_map[num] = 1
            else:
                freq_map[num] += 1
        
        # distribute the key/num in the buckets according to their frequency
        for key, value in freq_map.items():
            bucket_list[value].append(key)
        
        remaining = k
        for i in range(len(bucket_list)-1, -1, -1):
            bucket = bucket_list[i]
            if len(bucket) <= remaining:
                k_top.extend(bucket)
            else:
                k_top.extend(bucket[:remaining])
            
            remaining -= len(bucket)
            if remaining == 0:
                break
            
        return k_top
        
        
        
        
        
class Solution1:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map: dict = {} #map number to it frequency

        for num in nums:    # O(n)
            if num not in freq_map:
                freq_map[num] = 1
            else:
                freq_map[num] += 1
        
        
        # sort dictionary
        ranked = sorted(freq_map, key=freq_map.get, reverse=True)   # O(n logn)
        return ranked[:k]

        # time complexity = O(n) * O(n logn) = O(n log n)