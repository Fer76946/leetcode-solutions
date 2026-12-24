class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left, right = max(weights), sum(weights)
        while left < right:
            mid = (left + right) // 2
            ships = 1
            cap = mid
            for w in weights:
                if cap - w < 0:
                    ships += 1
                    cap = mid
                cap -= w
            
            if ships <= days:
                right = mid
            else:
                left = mid + 1
        return left