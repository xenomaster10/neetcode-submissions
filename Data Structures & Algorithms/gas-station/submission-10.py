class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        for i in range(len(gas)):
            curr_gas = gas[i] -cost[i]
            for j in range(len(gas)):
                if curr_gas < 0:
                    break 
                curr_gas += gas[j] - cost[j]
                if j== len(gas): return i
        return -1