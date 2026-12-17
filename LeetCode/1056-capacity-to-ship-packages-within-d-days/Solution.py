class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)

        while low <= high:
            mid = low + (high - low) // 2

            total = 0
            days_needed = 1

            for weight in weights:
                if total + weight <= mid:
                    total += weight
                else:
                    days_needed += 1
                    total = weight

            if days_needed <= days:
                high = mid - 1
            else:
                low = mid + 1

        return low


        
        