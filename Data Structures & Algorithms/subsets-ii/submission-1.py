class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        n = len(nums)
        nums.sort()
        ans = []

        def solve(i, op):

            if i >= n:
                ans.append(op[:])
                return

            op.append(nums[i])
            solve(i+1, op)
            op.pop()

            j = i+1
            while j<n and nums[i]==nums[j]:
                j+=1
            solve(j, op)

        
        solve(0, [])

        return ans
            
