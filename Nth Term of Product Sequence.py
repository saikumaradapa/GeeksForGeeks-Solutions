class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        from collections import deque
        MOD = 10**9 + 7
        PHI = MOD - 1
        k = len(arr)
        buf = deque()
        s = 0
        for i in range(n, k - 1, -1):
            w = 1 if i == n else s
            buf.appendleft(w)
            s = (s + w) % PHI
            if len(buf) > k:
                s = (s - buf.pop()) % PHI
        ans = 1
        pre = 0
        for j in range(k):
            if j < len(buf):
                pre = (pre + buf[j]) % PHI
            ans = ans * pow(arr[j], pre, MOD) % MOD
        return ans
