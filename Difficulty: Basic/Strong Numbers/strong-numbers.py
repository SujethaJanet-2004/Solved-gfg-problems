class Solution:
    def isStrong(self, n):
        # code here
        og_n = n 
        total = 0
        while n > 0:
            digit = n % 10
            fact = 1
            for i in range(2,digit + 1):
                fact *= i
            total += fact 
            n = n//10
            
        if total == og_n:
            return True
        else:
            return False