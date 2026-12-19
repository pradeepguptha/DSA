class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans = []

        def pairs(arr, index, curr):
            if index == len(arr):
                ans.append(curr)
                return

            pairs(arr, index + 1, curr + [arr[index]])

            pairs(arr, index + 1, curr)

        pairs(nums, 0, [])

        return ans