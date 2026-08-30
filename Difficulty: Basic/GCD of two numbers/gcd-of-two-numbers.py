class Solution:
    def gcd(self, a, b):
        # code here
        while b != 0:
            remainder = a % b
            a = b
            b = remainder
        gcd = a
        
        return gcd