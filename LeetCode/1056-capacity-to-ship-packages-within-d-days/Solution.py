class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)

        while low <= high:
            mid = low + (high - low) // 2

            current_load = 0
            days_needed = 1

            for weight in weights:
                if current_load + weight > mid:
                    days_needed += 1
                    current_load = weight
                else:
                    current_load += weight

            if days_needed > days:
                low = mid + 1
            else:
                high = mid - 1

        return low
        
