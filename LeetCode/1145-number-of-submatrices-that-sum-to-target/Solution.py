class Solution:
    def numSubmatrixSumTarget(self, matrix: list[list[int]], target: int) -> int:
        rows = len(matrix)
        cols = len(matrix[0])

        count = 0

        for c1 in range(cols):
            row_sum = [0] * rows

            for c2 in range(c1,cols):
                for r in range(rows):
                    row_sum[r] += matrix[r][c2] 

                prefix_sum = 0
                freq = {0:1}

                for num in row_sum:
                    prefix_sum += num

                    count += freq.get(prefix_sum - target,0)

                    freq[prefix_sum] = freq.get(prefix_sum,0) + 1

        return count 
        