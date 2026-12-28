class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # base case of two numbers
        if len(nums) == 2:
            return [nums[0], nums[1]]

        for i in range(len(nums)):
            for j in range(len(nums)):
                if i != j:
                    if nums[i] + nums[j] == target:
                        if i < j:
                            return [i, j]
                        else:
                            return [j, i]