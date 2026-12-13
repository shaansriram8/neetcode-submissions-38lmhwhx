class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo = {}
        min_seen = float('inf')
        def dp(i):
            if i >= len(cost):
                return 0
            if i == len(cost)-1:
                return cost[i]
            if i in memo:
                return memo[i]
            memo[i] = cost[i] + min(dp(i+1), dp(i+2))
            return memo[i]
        return min(dp(0), dp(1))
