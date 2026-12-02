class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        if not position:
            return 0 

        stack = []
        cars = sorted(zip(position, speed), reverse = True)

        for pos, speed in cars:
            time = float(target - pos) / speed
            stack.append(time) # calc speed until end for each car and add to the stack

            if len(stack) >= 2 and stack[-1] <= stack[-2]: # if the stack has >= 2 cars and the car behind is faster than the one in front then it makes a valid fleet
                stack.pop() # remove the recent car as it merges into the existing fleet
        
        return len(stack)