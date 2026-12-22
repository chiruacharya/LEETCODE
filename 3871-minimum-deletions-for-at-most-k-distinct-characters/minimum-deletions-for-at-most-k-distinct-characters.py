class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # COMPLETELY OWN SOLVED
        # l = []
        # c=0
        # for i in s:
        #     if len(l)<k:
        #         if i not in l:
        #             l.append(i)
        #             continue
        #     if i not in l:
        #         c+=1
        # return c
        d = {}
        for i in s :
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        l = []
        for a,v in d.items():
            l.append(int(v))
        l.sort()
        l = l[::-1]
        return sum(l[k:])
            