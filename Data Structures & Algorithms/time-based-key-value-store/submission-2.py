class TimeMap:

    def __init__(self):
        self.storage = {}  # Dictionary where each key maps to a list of [value, timestamp] pairs

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.storage:
            self.storage[key] = []
        self.storage[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.storage:
            return ""
        
        elements = self.storage[key]
        l, r = 0, len(elements) - 1
        res = ""  

        # Perform binary search to find the latest timestamp <= the given timestamp
        while l <= r:
            middle = (l + r) // 2
            if elements[middle][1] <= timestamp:
                res = elements[middle][0]
                l = middle + 1 
            else:
                r = middle - 1 
        return res
