class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        prefix_sum = 0
        count = 0
        freq = {0:1}

        for num in nums:
            prefix_sum += num

            res = prefix_sum - goal

            if res in freq:
                count += freq[res]

            freq[prefix_sum] = freq.get(prefix_sum,0) + 1

        return count 
        

        