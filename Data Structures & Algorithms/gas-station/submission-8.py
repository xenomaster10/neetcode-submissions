class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        for i in range(gas):
            curr_gas = gas[i] -cost[i]
            for j in range(gas):
                if curr_gas < 0:
                    return
                curr_gas += gas[j] - cost[j]
                if j== len(gas): return i
        return -1