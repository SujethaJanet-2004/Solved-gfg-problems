class Solution:
    def armstrongNumber (self, n):
        # code here 
        og_n = n
        count = 0
        while n > 0:
            count += 1
            n = n//10
            
        n = og_n
        sum_digits = 0
        
        while n > 0:
            digit = n % 10
            sum_digits += digit**count
            n = n//10
            
        if og_n == sum_digits:
            return True
        else:
            return False