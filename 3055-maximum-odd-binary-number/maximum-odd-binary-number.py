class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        # COMPLETELY OWN SOLVED
        c = sum([1 for i in s if i=="1"])
        return "1"*(c-1)+"0"*(len(s)-c)+"1"