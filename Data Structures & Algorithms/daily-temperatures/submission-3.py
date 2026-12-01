class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)

        for index, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]: # if the current temp is bigger than most recent in stack
                stack_temp, stack_index = stack.pop()
                res[stack_index] = index - stack_index # add to result at that index with the amount of days (difference in index)
            stack.append((temp, index))
        
        return res
