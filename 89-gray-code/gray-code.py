class Solution:
    def grayCode(self, n: int) -> list[int]:
        res=[]
        for i in range(2**n):
            res.append(i^(i//2))
        return res
        