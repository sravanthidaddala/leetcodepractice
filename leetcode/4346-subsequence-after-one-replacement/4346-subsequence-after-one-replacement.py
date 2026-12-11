class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m=len(t)
        if len(s)>m:
            return False
        a=-1
        b=-1
        for char in s:
            nb=t.find(char,b+1)
            b=min(a+1,m if nb==-1 else nb)
            na=t.find(char,a+1)
            a=m if na==-1 else na
            if b>=m:
                return False
        return True
        