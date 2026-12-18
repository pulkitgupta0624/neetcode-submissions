class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        n = len(s)

        l = 0
        r = 0

        freq = [False] * 128

        ans = 0

        while r < n:

            while freq[ord(s[r])] == True:
                freq[ord(s[l])] = False
                l += 1

            freq[ord(s[r])] = True
            ans = max(ans, r - l + 1)
            r += 1

        return ans
        