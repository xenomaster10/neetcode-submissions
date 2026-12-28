class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        return [task - 26 for task in tasks]