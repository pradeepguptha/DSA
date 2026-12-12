class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        ans = [""] * len(s)

        if len(s) != len(indices):
            return ""

        for i in range(len(indices)):
            ans[indices[i]] = s[i]

        return "".join(ans)