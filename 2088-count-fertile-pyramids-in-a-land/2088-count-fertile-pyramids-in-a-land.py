class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count_regular(g: list[list[int]]) -> int:
            m, n = len(g), len(g[0])
            total = 0
            # Start from the bottom row
            dp = g[-1][:]
            
            for r in range(m - 2, -1, -1):
                new_dp = g[r][:]
                for c in range(1, n - 1):
                    if g[r][c] == 1:
                        new_dp[c] = min(dp[c - 1], dp[c], dp[c + 1]) + 1
                        total += new_dp[c] - 1
                dp = new_dp
                
            return total

        return count_regular(grid) + count_regular(grid[::-1])