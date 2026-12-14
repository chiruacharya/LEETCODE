class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        # COMPLETELY OWN SOLVED
        c = 0
        for i in nums:
            for j in str(i):
                if  str(digit) == j:
                    c+=1
        return c
