class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        if not position: # Base Case
            return 0 

        stack = []
        cars = sorted(zip(position, speed), reverse = True) # stores list of tuples in descending order 

        for pos, speed in cars:
            time = float(target - pos) / speed # calculate the speed for each car & add to stack
            stack.append(time)
            if len(stack) >= 2 and stack[-1] <= stack[-2]: # for a fleet to be valid there must be at least 2 cars, and the behind car must catch up to front car
                stack.pop() # remove the recent car as its added to the "fleet"
        
        return len(stack) # return the len of the stack to get how many fleets there are 
