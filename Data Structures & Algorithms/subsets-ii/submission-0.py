class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort() 
        self.res = []
        self.subset = [] 

        def dfs(index): 

            if index == len(nums):
                self.res.append(self.subset.copy())
                return
            
            self.subset.append(nums[index])
            dfs(index + 1)

            self.subset.pop()

            nxt_index = index+ 1
            while nxt_index < len(nums) and nums[index] == nums[nxt_index]: 
                nxt_index+=1 
            
            dfs(nxt_index)
        
        dfs(0)
        return self.res

