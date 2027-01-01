# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:
from bisect import bisect_left
class Solution:
    def firstBadVersion(self, n: int) -> int:
        return bisect_left(range(n), True, 1, key=isBadVersion)