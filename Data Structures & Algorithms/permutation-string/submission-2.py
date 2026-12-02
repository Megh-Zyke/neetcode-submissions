class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_list = [0]*26
        for s in s1: 
            s1_list[ord(s) - ord('a')] +=  1
        
        s2_list = [0]*26

        for s in s2[:len(s1)]:
            s2_list[ord(s) - ord('a')] +=  1
        
        l = 0 
        r = len(s1) - 1

        while r < len(s2): 
            if s2_list == s1_list:
                return True
            
            else:
                s2_list[ord(s2[l]) - ord('a')] -=  1
                r+=1 
                
                l+=1 
                if r < len(s2) : 
                    s2_list[ord(s2[r]) - ord('a')] +=  1
                else:
                    return False
        return False

