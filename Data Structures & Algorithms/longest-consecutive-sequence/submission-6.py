class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        solution = 0
        for num in numSet:
            lenght = 1
            if num -1 not in numSet:
                while num + lenght in numSet:
                    lenght +=1
                solution = max(solution, lenght)
        return solution