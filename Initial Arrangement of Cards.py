class Solution:
    def rotation(self, n: int) -> list[int]:
        tree = [0] * (n + 1)
        for i in range(1, n + 1):
            tree[i] += 1
            j = i + (i & -i)
            if j <= n:
                tree[j] += tree[i]

        LOG = 1
        while LOG * 2 <= n:
            LOG *= 2

        def kth(k):
            pos = 0
            step = LOG
            while step:
                nxt = pos + step
                if nxt <= n and tree[nxt] < k:
                    pos = nxt
                    k -= tree[nxt]
                step //= 2
            return pos + 1

        def remove(i):
            while i <= n:
                tree[i] -= 1
                i += i & -i

        res = [0] * n
        p = 0
        m = n
        for k in range(1, n + 1):
            p = (p + k) % m
            idx = kth(p + 1)
            res[idx - 1] = k
            remove(idx)
            m -= 1
        return res
