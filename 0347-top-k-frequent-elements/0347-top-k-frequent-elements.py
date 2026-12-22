class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        mp = {}
        for ele in nums:
            mp[ele] = mp.get(ele, 0) + 1
        n = len(nums)
        bucket = [[] for _ in range(n + 1)]

        for ele, freq in mp.items():
            bucket[freq].append(ele)
        
        ans = []
        for count in range(len(bucket)-1, 0, -1):
            for num in bucket[count]:
                if len(ans) == k:
                    return ans
                ans.append(num)
        return ans