class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0 
        l = 0 
        r= 0
        hashmap = {} 
        while r < len(s):
            hashmap[s[r]] = hashmap.get(s[r], 0) + 1

            while (r - l + 1) -  max(hashmap.values()) > k:
                hashmap[s[l]] -= 1
                l += 1

            res = max(res, r - l + 1)
            r+=1
        return res
            
