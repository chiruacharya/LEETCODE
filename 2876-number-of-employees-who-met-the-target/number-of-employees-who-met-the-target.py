class Solution:
    def numberOfEmployeesWhoMetTarget(self, hours: List[int], target: int) -> int:
        # COMPLETELY OWN SOLVED
        return sum([1 for i in hours if i >= target])