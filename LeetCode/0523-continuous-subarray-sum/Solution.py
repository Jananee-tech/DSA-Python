class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        prefix_sum = 0
        hash_map = {0:-1}
        n = len(nums)

        for i in range(n):
            prefix_sum += nums[i]

            rem = prefix_sum % k 

            if rem in hash_map:
                diff = i - hash_map[rem]
                if diff >= 2:
                    return True 
            else:
                hash_map[rem] = i

        return False


        