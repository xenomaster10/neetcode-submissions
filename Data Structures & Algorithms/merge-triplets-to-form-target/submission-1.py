class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        sol = [0]*n
        for j in range(len(triplets)):
            if triplets[0] > target[0] or triplets[1] > target[1] or triplets[2] > target[2]:
                continue
            for i in range(3):
                if triplets[i] == target[i]:
                    sol[i] = 1
        return sum(sol) == 3
        