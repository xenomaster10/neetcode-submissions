class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        sol, tmp_count = 0, 1
        if len(nums) == 0:
            return 0
        last = nums[0]

        print(nums)
        for num in nums[1:]:
            if last == num:
                continue
            if num -1 == last:
                print(tmp_count)
                tmp_count += 1
                sol = max(sol, tmp_count)
            else:
                tmp_count = 1
            last = num
        return sol

