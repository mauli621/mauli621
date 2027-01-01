class Solution(object):
    def minimumSumSubarray(self, nums, l, r):
        best = float('inf')
        for start in range(len(nums)):
            total = 0
            for end in range(start, min(len(nums), start + r)):
                total += nums[end]
                if end - start + 1 >= l and total > 0 and total < best:
                    best = total
        return -1 if best == float('inf') else best

        