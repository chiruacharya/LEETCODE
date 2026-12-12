class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        # COMPLETELY OWN SOLVED
        l = [0]
        for i in nums:
            l.append(l[-1]+i)
        return l[1:]