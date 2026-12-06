class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        y=[]
        for i in range(2):
            for j in nums:
                y.append(j)
        return y
        