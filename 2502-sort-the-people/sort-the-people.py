class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        # COMPLETELY OWN SOLVED
        d = {heights[i]:names[i] for i in range(len(names))}
        l1 = []
        for i in sorted(heights)[::-1]:
            l1.append(d[i])
        return l1