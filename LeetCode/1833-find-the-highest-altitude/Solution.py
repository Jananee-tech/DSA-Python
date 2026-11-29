class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        cur_al = 0
        high_al = 0

        for num in gain:
            cur_al += num
            high_al = max(high_al,cur_al)

        return high_al
  
        