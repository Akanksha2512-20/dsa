class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowel = {'a', 'e', 'i', 'o', 'u'}
        max_len = 0
        l =  res = 0
        for r in range(len(s)):
            if s[r] in vowel:
                res+=1
            while r-l+1>k:
                if s[l] in vowel:
                    res-=1
                l+=1   

            max_len = max(max_len,res)

        return max_len