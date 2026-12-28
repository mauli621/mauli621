class Solution:
    def minLights(self, lights):
        n = len(lights)
        arr = [0] * (n + 1)

        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                arr[left] += 1
                arr[right + 1] -= 1

        count = 0
        cover = 0
        i = 0

        while i < n:
            cover += arr[i]

            if cover == 0:
                count += 1

                # New bulb covers i to i+2
                pos = min(i + 1, n - 1)

                left = max(0, pos - 1)
                right = min(n - 1, pos + 1)

                arr[left] += 1
                arr[right + 1] -= 1

                cover += 1

            i += 1

        return count