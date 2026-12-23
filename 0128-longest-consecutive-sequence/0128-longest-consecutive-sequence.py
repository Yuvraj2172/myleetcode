class Solution:
    def longestConsecutive(self, arr: List[int]) -> int:
        if len(arr) == 0:
            return 0
        arr = sorted(set(arr))

        ans, temp = 1,1

        for i in range(1, len(arr)):
            if arr[i] == arr[i-1] + 1:
                temp +=1
            else:
                ans = max(temp, ans)
                temp = 1
        return max(ans, temp)