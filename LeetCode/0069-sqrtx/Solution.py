class Solution:
    def mySqrt(self, x: int) -> int:
        low = 0
        high = x 
        while low <= high:
            mid = low + (high - low) // 2
            mid_sqrt = mid * mid

            if mid_sqrt == x:
                return mid 

            elif mid_sqrt > x:
                high = mid - 1

            else:
                low = mid + 1

        return high
        
        