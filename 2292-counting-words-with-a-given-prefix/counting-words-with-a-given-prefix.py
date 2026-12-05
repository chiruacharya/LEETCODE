class Solution:
    def prefixCount(self, words: list[str], pref: str) -> int:
        # COMPLETELY OWN SOLVED
        n ,c = len(pref),0
        for i in words:
            if pref == i[:n]:
                c +=1
        return c