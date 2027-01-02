class Solution(object):
    def findSpecialInteger(self, arr):
        a = len(arr) * 0.25
        for i in arr:
            if arr.count(i) > a:
                return i
        