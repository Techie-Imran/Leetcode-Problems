class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        n = high = len(s)
        low = 0
        res = []
        for i in range(n):
            if s[i] == 'I':
                res.append(low)
                low += 1
            else:
                res.append(high)
                high -= 1
            if low == high:
                res.append(low)
        return res
            