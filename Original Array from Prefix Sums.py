class Solution:
    def decodeArray(self, presum: list[int]) -> list[int]:
        for i in range(len(presum) - 1, 0, -1):
            presum[i] -= presum[i - 1]
        return presum
