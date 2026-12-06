class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        prefix_sum = 0
        hash_map = {0:1}
        count = 0

        for num in nums:
            prefix_sum += num

            cur_sum = prefix_sum - goal

            if cur_sum in hash_map:
                count += hash_map[cur_sum]

            hash_map[prefix_sum] = hash_map.get(prefix_sum,0) + 1

        return count
        

        