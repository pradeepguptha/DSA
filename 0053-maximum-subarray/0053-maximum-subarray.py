class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr_sum = nums[0]
        max_sum = curr_sum
        for i in range(1,len(nums)):
            if curr_sum  < 0 :
                curr_sum = 0 
            curr_sum += nums[i]
            max_sum = max(curr_sum , max_sum)

            if curr_sum  < 0 :
                curr_sum = 0 
        return max_sum

        