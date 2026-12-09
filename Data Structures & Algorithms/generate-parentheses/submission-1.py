class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        curr = []

        def backtrack(openCount, closeCount):
            if len(curr) == n * 2: # Base Case - curr is equal to len of input n * 2 (2 brackets per n)
                res.append("".join(curr))
                return
            
            # Rule 1 - We can add an opener "(" if openCount is less than n
            if openCount < n:
                curr.append("(")
                backtrack(openCount + 1, closeCount) # backtrack with incremented num of opens
                curr.pop()
            
            # Rule 2 - We can add a closer ")" if closeCount is less than openCount
            if closeCount < openCount:
                curr.append(")")
                backtrack(openCount, closeCount + 1)
                curr.pop()
            
        backtrack(0,0)
        return res


