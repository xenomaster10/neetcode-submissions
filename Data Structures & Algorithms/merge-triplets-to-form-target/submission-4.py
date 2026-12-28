class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        sol = [0]*3
        for j in range(len(triplets)):
            if triplets[j][0] > target[0] or triplets[j][1] > target[1] or triplets[j][2] > target[2]:
                continue
            for i in range(3):
                if triplets[j][i] == target[i]:
                    sol[i] = 1
        return sum(sol) == 3
        