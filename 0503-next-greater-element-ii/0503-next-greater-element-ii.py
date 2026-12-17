class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        nge = {}
        stack = []
        ans = []

        n = len(nums)

        for i in range(2 * n):
            num = nums[i % n]

            while stack and nums[stack[-1]] < num:
                nge[stack.pop()] = num

            if i < n:
                stack.append(i)

        for i in range(n):
            ans.append(nge.get(i, -1))

        return ans