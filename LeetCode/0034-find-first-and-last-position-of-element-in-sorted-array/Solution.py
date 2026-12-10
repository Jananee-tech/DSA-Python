class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        first = -1
        last = -1

        low = 0
        high = len(nums) - 1

        # first occurence
        while low <= high:
            mid = low + (high - low) // 2
            if nums[mid] < target :
                low = mid + 1
            elif nums[mid] > target:
                high = mid - 1
            else:
                first = mid
                high = mid - 1

        # last occurence
        low = 0
        high = len(nums) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if nums[mid] > target:
                high = mid - 1
            elif nums[mid] < target:
                low = mid + 1
            else:
                last = mid
                low = mid + 1

        return [first,last]
        