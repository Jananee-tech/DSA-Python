class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums_set = set(nums)
        maxi = 0

        for num in nums_set:
            prev = num - 1

            if prev not in nums_set:
                length = 1
                next_el = num + 1

                while next_el in nums_set:
                    length += 1
                    next_el = next_el + 1

                maxi = max(maxi,length)

        return maxi