class Solution(object):
    def triangleType(self, nums):
        nums.sort()
        a, b, c = nums[0], nums[1], nums[2]
        
        if a + b <= c:
            return "none"
        
        if a == c:
            return "equilateral"
        elif a == b or b == c:
            return "isosceles"
        else:
            return "scalene"