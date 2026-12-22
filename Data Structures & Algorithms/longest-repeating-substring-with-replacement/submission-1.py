class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # ans = 0

        # for i in range(len(s)):
        #     freq = {}
        #     maxf = 0
        #     for j in range(i, len(s)):
        #         freq[s[j]] = 1 + freq.get(s[j], 0)
        #         maxf = max(maxf, freq[s[j]])

        #         if (j-i+1) - maxf <= k:
        #             ans = max(ans, j-i+1)

        # return ans

        ans = 0
        l = 0
        maxf = 0
        freq = {}

        for r in range(len(s)):
            freq[s[r]] = 1 + freq.get(s[r], 0)
            maxf = max(maxf, freq[s[r]])

            while (r-l+1)-maxf > k:
                freq[s[l]] -= 1
                l += 1

            ans = max(ans, r-l+1)

        return ans