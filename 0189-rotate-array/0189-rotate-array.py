class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        k = k % len(nums)

        a = nums[-k:]
        b = nums[:-k]

        nums[:] = a + b

        