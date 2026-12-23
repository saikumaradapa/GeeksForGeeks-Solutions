from collections import deque

class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        dq = deque()
        for x in arr:
            if dq and x < dq[0]:
                dq.append(x)
            else:
                dq.appendleft(x)
        return list(dq)
