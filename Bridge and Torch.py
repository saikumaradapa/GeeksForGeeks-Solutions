class Solution:
    def minTime(self, times: list[int]) -> int:
        times.sort()
        n = len(times)
        total = 0
        while n > 3:
            a, b = times[0], times[1]
            y, z = times[n - 2], times[n - 1]
            total += min(b + a + z + b, z + a + y + a)
            n -= 2
        if n == 3:
            total += times[0] + times[1] + times[2]
        elif n == 2:
            total += times[1]
        else:
            total += times[0]
        return total
