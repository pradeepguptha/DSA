class Solution:
    def compress(self, chars: list[str]) -> int:
        l = 0
        c = 0

        for r in range(len(chars)):
            if r == len(chars)-1 or chars[r] != chars[r+1]:
                chars[c] = chars[l]
                c += 1

                count = r - l + 1

                if count > 1:
                    for x in str(count):
                        chars[c] = x
                        c += 1

                l = r + 1

        return c