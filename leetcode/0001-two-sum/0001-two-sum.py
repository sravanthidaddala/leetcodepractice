class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        #bruteforce method O(n^2)
       # i=0
        #for i in range(nums[i]):
         #   for j in range(i+1,len(nums)):
          #      if nums[i]+nums[j]==target:
           #         return[i,j]
           #less time complexity using hash map
            dict={}
            i=0
            for i in range(len(nums)):
                num=nums[i]
                if target-num in dict:
                    return [i,dict[target-num]]
                dict[num]=i

        