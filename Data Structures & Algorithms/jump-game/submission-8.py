class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        if n == 1:return True
        if nums[0] == 0:return False


        curr = nums[0]
        maxi = nums[0]

        for i in range(1, n):
            maxi = max(maxi, i+nums[i])
            if maxi >=n-1:
                return True
            
            if i == curr:
                if i == maxi:
                    return False
                
                else:
                    curr = maxi

        return False
            
