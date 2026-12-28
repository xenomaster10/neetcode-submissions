class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        pos_speed = sorted(zip(position, speed), reverse = True)
        times = ([a - b for a,b in zip([target]*n, position)])/speed
        print(times)

