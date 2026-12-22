from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        mp = Counter(list(s))
        ans = 0
        to_remove = len(mp) - k

        for v in sorted(mp.values()):
            if to_remove <= 0:
                break
            to_remove -=1
            ans += v
        return ans