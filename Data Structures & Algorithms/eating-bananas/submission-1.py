class Solution:
    def hoursToEat(self, piles: List[int], k: int) -> int:
        time = 0
        for pile in piles:
            time += math.ceil( pile / k)
        return time
    
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        best = l
        while l <= r:
            mid = (l + r) // 2
            time = self.hoursToEat(piles, mid)
            if time <= h:
                best = mid
                r = mid - 1
            if time > h:
                l = mid + 1
            
        return best