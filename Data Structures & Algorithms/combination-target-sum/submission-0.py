class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def backtrack(i, curr, total):
            if total == target:
                res.append(curr.copy())
                return
            elif total > target:
                return 
            elif i >= len(nums):
                return 
            
            curr.append(nums[i])
            backtrack(i, curr, total + nums[i])

            curr.pop()
            backtrack(i + 1, curr, total)
        
        backtrack(0, [], 0)
        return res
            
