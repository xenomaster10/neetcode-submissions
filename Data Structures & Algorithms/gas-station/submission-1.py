class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        for i in range(len(gas)):
            currentGas = 0
            for j in range(i,len(gas)):
                currentGas += gas[j]
                if currentGas - cost[j] < 0:
                    i = j+1
                    break
        return -1
                