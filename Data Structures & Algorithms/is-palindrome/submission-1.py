class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join([x.lower() for x in s if x.isalnum() == True])
        if s[::-1] == s:
            return True

        return False
        