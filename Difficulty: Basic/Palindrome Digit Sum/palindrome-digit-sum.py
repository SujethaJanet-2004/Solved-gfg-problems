class Solution:
    def isDigitSumPalindrome(self, n):
        #code here
        og_n = n
        total = 0
        rev = 0
        
        while n > 0:
            digit = n % 10
            total += digit
            n = n // 10
        
        og_total = total
        
        while total > 0:
            digit = total % 10
            rev = rev * 10 + digit
            total = total// 10
       
        if og_total == rev:
            return True
        else:
            return False
        