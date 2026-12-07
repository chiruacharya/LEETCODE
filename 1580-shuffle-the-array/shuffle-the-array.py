class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        # COMPLETELY OWN SOLVED
        a,b = 0,n 
        l = []
        for i in range(2*n):
            if i%2==0:
                l.append(nums[a])
                a+=1
            else:
                l.append(nums[b])
                b+=1
        return l
