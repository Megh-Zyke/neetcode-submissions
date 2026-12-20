class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        self.res = [] 
        self.subset= [] 

        n = len(nums)
        used = [False]*n
        def dfs(): 
            if len(self.subset) == n:
                self.res.append(self.subset.copy())
                return 
            
            for i in range(n):
                if used[i]:
                    continue
                
                self.subset.append(nums[i])
                used[i] = True
                dfs() 

                self.subset.pop()
                used[i] = False
        dfs()
        return self.res