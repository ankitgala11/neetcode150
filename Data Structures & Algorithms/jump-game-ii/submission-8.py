class Solution:
    def jump(self, nums):
        n = len(nums)

        if n <= 1:
            return 0

        curr = 0
        maxi = 0
        cnt = 0

        for i in range(n - 1):

            maxi = max(maxi, i + nums[i])

            if i == curr:
                if maxi == curr:
                    return -1

                cnt += 1
                curr = maxi

            if curr >= n - 1:
                return cnt

        return -1