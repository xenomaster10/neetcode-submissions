class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def canEat(k):
            return sum([math.ceil(bananas / k) for bananas in piles])
        l, r = 1, max(piles)
        sol = r
        while l <= r:
            middle = (l + r) // 2
            if canEat(middle) <= h:
                r = middle - 1
                sol = middle
            else:
                l = middle + 1
        return sol
            