class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        prefix_sum = 0
        freq = {0:1}
        count = 0

        for num in nums:
            if num % 2 != 0:
                prefix_sum += 1

            res = prefix_sum - k

            if res in freq:
                count += freq[res]

            freq[prefix_sum] = freq.get(prefix_sum,0) + 1

        return count
        