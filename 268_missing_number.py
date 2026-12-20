class Solution:
    def missingNumber(self, nums):
        n = len(nums)
        total = n * (n + 1)// 2
        for num in nums:
            total -= num
        return total

#runtime: 2ms, beats 61.92%
#memory: 20.46MB, beats 30.67%