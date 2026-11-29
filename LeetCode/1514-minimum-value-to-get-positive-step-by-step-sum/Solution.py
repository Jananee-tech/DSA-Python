class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        prefix_sum = 0
        minimum = 0

        for num in nums:
            prefix_sum += num
            minimum = min(prefix_sum,minimum)

        answer = 1 - minimum 

        return answer
        