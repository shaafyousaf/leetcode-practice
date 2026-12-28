class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        size = len(nums)
        for i in range(0, size):
            for j in range(0, size):
                if i != j:
                    if nums[i] == nums[j]:
                        return True

        return False