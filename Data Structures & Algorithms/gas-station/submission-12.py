class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        for i in range(len(gas)):
            curr_gas = gas[i] -cost[i]
            for j in range(1, len(gas)):
                if curr_gas < 0:
                    break
                curr_ind = (i + j) % len(gas)
                curr_gas += (gas[curr_ind] - cost[curr_ind])
                if curr_ind == len(gas): return i
        return -1