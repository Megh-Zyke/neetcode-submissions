class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        self.res = [] 
        self.subset = []

        def dfs(openN , closedN):
            if openN == n and closedN == n: 
                self.res.append("".join(self.subset))
                return 
            
            if openN < n: 
                self.subset.append("(")
                dfs(openN+1 , closedN)
                self.subset.pop()
            if closedN < openN:
                self.subset.append(")")
                dfs(openN , closedN+1)
                self.subset.pop()
        
        dfs(0,0)
        return self.res