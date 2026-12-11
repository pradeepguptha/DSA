class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:

        ans = []

        for a, b in intervals:

            if b < newInterval[0]:
                ans.append([a, b])

            elif a > newInterval[1]:
                ans.append(newInterval)
                newInterval = [a, b]

            else:
                newInterval[0] = min(a, newInterval[0])
                newInterval[1] = max(b, newInterval[1])

        ans.append(newInterval)

        return ans