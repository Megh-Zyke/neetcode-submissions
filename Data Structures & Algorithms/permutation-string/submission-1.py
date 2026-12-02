class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        len_s1 = len(s1)
        if len_s1 > len(s2):
            return False

        hash_map_s1 = {}
        for char in s1:
            if char not in hash_map_s1:
                hash_map_s1[char] = 0
            hash_map_s1[char] += 1

        l = 0
        r = len_s1 - 1
        while r < len(s2):
            hash_map_s2 = {}
            for char in s2[l : r + 1]:
                if char not in hash_map_s2:
                    hash_map_s2[char] = 0
                hash_map_s2[char] += 1

            if hash_map_s2 == hash_map_s1:
                return True

            l += 1
            r += 1

        return False