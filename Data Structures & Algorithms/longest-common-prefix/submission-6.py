class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        # bruteforce T O(n*2) S O(1)
        lcp = ''

        for i in range(len(strs[0])):
            for st in strs:
                if i == len(st) or st[i] != strs[0][i]:
                    return lcp
            lcp += strs[0][i]
        return lcp