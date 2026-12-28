class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        size = len(nums)
        maxN = []
        for i in range(0, size):

            if i + k > size:
                break
            
            tempObama = []
            for j in range(0, k):
                tempObama.append(nums[i + j])

            maxN.append(max(tempObama))
        return maxN



