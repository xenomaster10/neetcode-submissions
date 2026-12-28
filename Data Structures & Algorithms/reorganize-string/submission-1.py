import heapq
class Solution:
    def reorganizeString(self, s: str) -> str:
        occ = defaultdict(int)
        for ch in s:
            occ[ch] += 1
        pairs = [(-v,k) for k, v in occ.items()]
        heapq.heapify(pairs)
        res = []
        prev = None
        while pairs:
            v, k = heapq.heappop(pairs)
            if prev:
                heapq.heappush(pairs, prev)
                prev = None
            res.append(k)
            v += 1
            if v != 0:
                prev = (v, k)

        return "" if prev else "".join(res)


