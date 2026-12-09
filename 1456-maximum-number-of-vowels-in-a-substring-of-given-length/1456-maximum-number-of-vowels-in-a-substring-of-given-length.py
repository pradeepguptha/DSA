class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = "aeiou"

        curr = 0

        for i in range(k):
            if s[i] in vowels:
                curr += 1

        max_v = curr

        for r in range(k, len(s)):
            if s[r] in vowels:
                curr += 1

            if s[r - k] in vowels:
                curr -= 1

            max_v = max(max_v, curr)
        return max_v
        