class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        if len(num) == k:
            return "0"

        stack = []

        for r in range(len(num)):
            while stack and k > 0 and num[r] < stack[-1]:
                stack.pop()
                k -= 1

            stack.append(num[r])

        while k > 0 and stack:
            stack.pop()
            k -= 1

        return ''.join(stack).lstrip('0') or "0"