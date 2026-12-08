class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n,total,left=len(nums),sum(nums),0
        best,ans=float('inf'),0
        for i,x in enumerate(nums):
            left+=x
            a=left//(i+1)
            k=max(n-i-1,1)
            b=(total-left)//k
            if abs(a-b)<best:
                best=abs(a-b)
                ans=i
        return ans
        