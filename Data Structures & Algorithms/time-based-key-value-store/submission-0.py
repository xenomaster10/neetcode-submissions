class TimeMap:

    def __init__(self):
        storage = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        storage[key] = [value, timestamp]

    def get(self, key: str, timestamp: int) -> str:
        if key not in storage:
            return ""
        
        elements = storage[key]
        l, r = 0, len(elements) - 1
        while l <= r:
            middle = (l + r) // 2
            if elements[middle][1] < timestamp:
                l = middle + 1
            else:
                r = middle -1
        
        return elements[r][0]
