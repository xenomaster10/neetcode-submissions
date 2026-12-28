class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        totalGain = 0
        currentGain = 0
        res = 0
        for j in range(len(gas)):
            currentGain += gas[j] - cost[j]
            totalGain += gas[j]-cost[j]
            if currentGain < 0:
                j += 1
                res = j
                currentGain=0
                break
        return -1 if (totalGain < 0) else res
                