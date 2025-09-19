#pallindrome

class Solution:
    def ispalindrome(self, x:int) -> bool:
        if x<0:
            return False
        
        original = x
        reversed = 0

        while original != 0:
            digit = original % 10
            reversed = reversed * 10 + digit
            original //= 10
        
        return reversed == x
    