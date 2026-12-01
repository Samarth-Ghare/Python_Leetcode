from math import gcd

class Solution:
    def nthUglyNumber(self, n, a, b, c):
        ab = a // gcd(a, b) * b
        ac = a // gcd(a, c) * c
        bc = b // gcd(b, c) * c
        abc = ab // gcd(ab, c) * c
        left, right = 1, 2 * 10**9
        while left < right:
            middle = (left + right) // 2
            count = (middle // a + middle // b + middle // c
                     - middle // ab - middle // ac - middle // bc + middle // abc)
            if count >= n:
                right = middle
            else:
                left = middle + 1
        return left