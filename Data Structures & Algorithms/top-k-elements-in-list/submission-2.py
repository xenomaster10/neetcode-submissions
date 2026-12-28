class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        memo = {}
        for num in nums:
            memo[num] = memo.get(num,0) + 1
        a = list(sorted(memo.items(), key = lambda x: (x[0],x[1])[1]))
        print(a)
        return [x[0] for x in a[len(a)-k:]]
