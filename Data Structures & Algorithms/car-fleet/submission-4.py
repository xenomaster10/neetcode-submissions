from typing import List

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        # Sort cars by position in descending order
        pos_speed = sorted(zip(position, speed), reverse=True)
        
        # Calculate time for each car to reach the target
        times = [(target - pos) / spd for pos, spd in pos_speed]
        
        stack = []  # This will hold the times of the fleets
        
        for time in times:
            # If the current car takes more time than the last car in the stack,
            # it forms a new fleet
            if not stack or time > stack[-1]:
                stack.append(time)
        
        # The size of the stack represents the number of fleets
        return len(stack)
