class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        self.res = []
        candidates.sort()
        
        def dfs(index , curr , total): 
            if total == target: 
                self.res.append(curr.copy())
                return
            
            if index >= len(candidates) or total > target: 
                return
            
            curr.append(candidates[index])

            dfs(index + 1 , curr , total + candidates[index])
            curr.pop()

            next_idx = index+1
            while next_idx < len(candidates) and candidates[index] == candidates[next_idx]:
                next_idx += 1 
            
            dfs(next_idx, curr, total)
        
        dfs(0,[],0)
        return self.res