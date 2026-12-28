class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        size = len(nums)
        obama = {}
        for i in range(0, size):
            obama[nums[i]] = 1

        return size > len(obama)
        
        

