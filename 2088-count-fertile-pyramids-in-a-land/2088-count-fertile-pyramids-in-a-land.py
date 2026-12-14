class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        if len(grid) < 2 or len(grid[0]) < 3:
            return 0
        def count(g):
            m, n = len(g), len(g[0])
            dp = [row[:] for row in g]
            total = 0
            for r in range(m-2, -1, -1):
                for c in range(1, n-1):
                    if dp[r][c]:
                        dp[r][c] = 1 + min(dp[r+1][c-1], dp[r+1][c], dp[r+1][c+1])
                        total += dp[r][c] - 1
            return total
        return count(grid) + count(grid[::-1])