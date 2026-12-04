class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum=nums[0]
        curr_sum=0
        for i in nums:
            curr_sum+=i
            max_sum=max(curr_sum,max_sum)
            if curr_sum<=0:
                curr_sum=0
        return max_sum
        
        
        