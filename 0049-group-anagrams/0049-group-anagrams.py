class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        mp = {}

        for s in strs:
            temp = "".join(sorted(s))
            if temp in mp:
                mp[temp].append(s)
            else:
                mp[temp] = [s]
        ans = []
        for key, value in mp.items():
            ans.append(value)
        return ans