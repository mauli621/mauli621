class Solution(object):
    def toggleLightBulbs(self, bulbs):
        lst1 = []
        lst2 = []
        for i in bulbs:
            if i in lst1:
                lst2.append(i)
                lst1.remove(i)
            else:
                lst1.append(i)
        return sorted(lst1)