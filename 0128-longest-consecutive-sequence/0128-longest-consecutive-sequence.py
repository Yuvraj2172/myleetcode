class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        st = set(nums)
        best = 0

        for x in st:
            if x - 1 not in st:
                temp = 1
                while x + temp in st:
                    temp = temp + 1
                best = max(best, temp)
        return best