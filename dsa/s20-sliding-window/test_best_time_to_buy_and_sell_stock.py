from best_time_to_buy_and_sell_stock import Solution


def test_examples():
    s = Solution()
    assert s.maxProfit([7, 1, 5, 3, 6, 4]) == 5
    assert s.maxProfit([7, 6, 4, 3, 1]) == 0
    assert s.maxProfit([1]) == 0
    assert s.maxProfit([2, 4, 1, 7]) == 6


def test_large():
    assert Solution().maxProfit(list(range(100_000, 0, -1)) + [200_000]) == 199_999
