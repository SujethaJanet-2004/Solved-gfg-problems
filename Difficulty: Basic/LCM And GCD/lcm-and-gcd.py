class Solution:
    def lcmAndGcd(self, a : int, b : int) -> List[int]:
        # code here
        og_a = a
        og_b = b
        while b != 0:
            remainder = a % b
            a = b
            b = remainder
            
        gcd = a 
        
        lcm = (og_a * og_b) // gcd
        
        return[lcm,gcd]