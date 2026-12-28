class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        totalGain = 0
        res = 0
        for i in range(len(gas)):
            currentGain = 0
            for j in range(i,len(gas)):
                currentGain += gas[j] - cost[j]
                totalGain += gas[j]-cost[j]
                if currentGain < 0:
                    i = j+1
                    res = i
                    break
        return -1 if (totalGain < 0) else res
                