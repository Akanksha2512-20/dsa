class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        res = []
        if len(p) > len(s):
           return res
        p_count = [0]*26
        s_count = [0]*26
        for i in range(len(p)):
            p_count[ord(p[i])-ord('a')]+=1
            s_count[ord(s[i])-ord('a')]+=1
        if p_count==s_count:
            res.append(0)
        left = 0
        for right in range(len(p),len(s)):
            s_count[ord(s[right])-ord('a')]+=1
            while right-left+1 > len(p):
                s_count[ord(s[left])-ord('a')]-=1
                left+=1

            if s_count==p_count:
                res.append(left) 
        return res               


