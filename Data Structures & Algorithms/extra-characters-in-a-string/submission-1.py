class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        word_set = set(dictionary)
        n = len(s)
      
        max_word_len = max(len(word) for word in dictionary) if dictionary else 0
      
        dp = [0] * (n + 1)
      
        for i in range(1, n + 1):
            dp[i] = dp[i - 1] + 1

            for j in range(max(0, i - max_word_len), i):
                if s[j:i] in word_set:
                    dp[i] = min(dp[i], dp[j])
      
        return dp[n]