class Solution:
    def sumOfGP(self, n, a, r):
        #code here
        if r == 1:
            return n * a
        sum_of_gp = a*((r**n)-1) // (r - 1)
        return sum_of_gp
