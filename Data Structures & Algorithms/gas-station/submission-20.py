class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        station = 0
        tank = 0
        total_gas = 0
        sol = 0
        while station <= len(gas):
            tank += (gas[station] - cost[station])
            total_gas += (gas[station] - cost[station])
            if tank < 0:
                tank = 0
                station += 1
                sol = station + 1
                continue
            station += 1

        return -1 if total_gas + tank < 0 else sol