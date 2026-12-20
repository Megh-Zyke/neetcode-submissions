class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        self.res = []
        map_ = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        if digits == "" : 
            return []

        def dfs(curr, index ): 
            if index == len(digits): 
                self.res.append(curr)
                return
            
            for char in map_[digits[index]]:
                dfs(curr + char, index+1  ) 
        
        dfs("",0)

        return self.res