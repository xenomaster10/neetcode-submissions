from collections import defaultdict
class CountSquares:

    def __init__(self):
        self.points = defaultdict(int)

    def add(self, point: List[int]) -> None:
        self.points[(point[0],point[1])] += 1

    def count(self, point: List[int]) -> int:
        for p in self.points:
            qx, qy = point[0], point[1]
            px, py = p[0], p[1]
            p1, p2 = [qx, py], [px, qy]
        return self.points[p1] * self.points[p2]





