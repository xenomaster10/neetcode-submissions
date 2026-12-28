class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances =  [ point[0]**2 + point[1]**2 for point in points ]
        