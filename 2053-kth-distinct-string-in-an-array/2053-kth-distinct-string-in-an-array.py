class Solution(object):
    def kthDistinct(self, arr, k):
        lst = []
        seen = set()  
        for i in arr:
            if i not in seen:
                lst.append(i)
                seen.add(i)
            elif i in lst:
                lst.remove(i)
                
        return lst[k - 1] if len(lst) >= k else ""
