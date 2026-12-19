class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        arr = list(range(1, n + 1))
        ans = []

        def pairs(arr, index, curr):
            if len(curr) == k:
                ans.append(curr)
                return
            if index == len(arr):
                return
            pairs(arr, index + 1, curr + [arr[index]])
            pairs(arr, index + 1, curr)

        pairs(arr, 0, [])
        return ans