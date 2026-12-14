class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        target = sum(nums) - x

        if target < 0:
            return -1

        l = 0
        csum = 0
        maxlen = -1

        for r in range(len(nums)):
            csum += nums[r]

            while l <= r and csum > target:
                csum -= nums[l]
                l += 1

            if csum == target:
                length = r - l + 1
                maxlen = max(maxlen, length)

        return len(nums) - maxlen if maxlen != -1 else -1