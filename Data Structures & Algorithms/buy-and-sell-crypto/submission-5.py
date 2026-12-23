class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0 
        for initial_number in range(len(prices) - 1):
            for later_number in range(initial_number + 1, len(prices)):
                if prices[later_number] - prices[initial_number] > profit:
                    profit = prices[later_number] - prices[initial_number]
        
        return profit 

