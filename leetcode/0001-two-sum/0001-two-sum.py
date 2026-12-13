class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen={}
        n=len(nums)
        for i in range(n):
            complement=target-nums[i]
            if complement in seen:
             return [i,seen[complement]]
            seen[nums[i]]=i
        return[]



        
                