class Solution(object):
    def finalValueAfterOperations(self, operations):
        X = 0
        for i in operations:
            if i == "X++":
                X = X + 1
            elif i == "X--":
                X = X - 1
            elif i == "++X":
                X = X + 1
            elif i == "--X":
                X = X - 1
        return X
        