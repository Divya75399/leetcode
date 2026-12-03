class Solution:
    def lengthOfLongestSubstring(self, s):
        max_len = 0

        for i in range(len(s)):
            sub = ""

            for j in range(i, len(s)):
                if s[j] in sub:
                    break

                sub += s[j]
                max_len = max(max_len, len(sub))

        return max_len