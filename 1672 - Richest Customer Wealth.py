class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        max_wealth = 0

        for customer in accounts:
            wealth = 0
            for money in customer:
                wealth += money

            if wealth > max_wealth:
                max_wealth = wealth

        return max_wealth