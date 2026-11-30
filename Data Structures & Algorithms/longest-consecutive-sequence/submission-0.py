class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)

        result = 0 

        for i in range(len(nums)):
            currRes = 0
            if nums[i] - 1 not in numSet: 
                tempNum = nums[i]
                while tempNum in numSet:
                    currRes += 1
                    tempNum +=1
                result = max(result, currRes)
        return result
            