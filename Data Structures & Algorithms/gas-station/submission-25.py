class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        tank = total_net = sol = 0
        for i in range(len(gas)):
            net = gas[i] - cost[i]
            tank += net
            total_net += net
            if tank < 0:
                tank = 0
                i += 1
                sol = i
                continue
        return -1 if total_net < 0 else sol