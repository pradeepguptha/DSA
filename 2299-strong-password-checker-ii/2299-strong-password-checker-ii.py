class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        ans = []
        l = 0

        for i in range(len(password)):
            if password[i].isupper() and "u" not in ans:
                ans.append("u")
            elif password[i].islower() and "l" not in ans:
                ans.append("l")
            elif password[i].isdigit() and "d" not in ans:
                ans.append("d")
            elif password[i] in "!@#$%^&*()-+" and "s" not in ans:
                ans.append("s")

            if i > 0 and password[i] != password[i-1]:
                l += 1

        return len(ans) == 4 and l + 1 == len(password) and len(password) >= 8