class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        curr = []

        def backtrack(openCount, closeCount):
            if len(curr) == 2 * n: # Base Case is that the lenght of curr is equal to double input n (2 brackets per n)
                res.append("".join(curr))
                return
            
            # Rule 1 - We can add an opener if the openCount is less than n
            if openCount < n:
                curr.append("(")
                backtrack(openCount + 1, closeCount)
                curr.pop()
            
            # Rule 2 - We can add a closer if there is less closers than openers
            if openCount > closeCount:
                curr.append(")")
                backtrack(openCount, closeCount + 1)
                curr.pop()
            
        backtrack(0,0)
        return res
            


