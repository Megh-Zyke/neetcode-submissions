class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #sort the list 
        nums = sorted(nums) 
        res = []
        if nums[0] > 0: 
            return res
        
        for i in range(len(nums)):
            if i >0 and nums[i] == nums[i-1]:
                continue
            a = nums[i]
            l = i + 1
            r = len(nums) - 1

            while l < r: 

                sum_ = a + nums[l] + nums[r]
                if sum_ > 0: 
                    r-=1
                elif sum_<0: 
                    l+=1
                elif sum_ == 0: 
                    res.append([a , nums[l] , nums[r]])
                    r-=1 
                    l+=1 
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1

        return res