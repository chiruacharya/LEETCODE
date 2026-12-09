class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # COMPLETELY OWN SOLVED
        c = 0
        d = {}
        for i in arr:
            if i in d:
                d[i]+=1
            else:
                d[i] = 1
        l1 = []
        for i,v in d.items():
            if v== 1:
                l1.append(i)
        if len(l1)>=k:
            return(l1[k-1])
        else:return ""