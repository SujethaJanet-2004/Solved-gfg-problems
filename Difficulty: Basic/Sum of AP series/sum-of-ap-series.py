class Solution:
    def sumOfAP(self, n, a, d):
        # code here
        sum_of_ap = (n/2) * ((2 * a)+(n - 1)*d)
        return int(sum_of_ap)