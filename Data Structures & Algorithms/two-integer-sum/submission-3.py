class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_hash = {}
        for i in range(len(nums)):
            first = nums[i]
            second = target - first

            

            # search hash instead of list
            if second in nums_hash:
                j = nums_hash[second]
                break
            else:
                nums_hash[first] = i
            
        return [j, i]
                
