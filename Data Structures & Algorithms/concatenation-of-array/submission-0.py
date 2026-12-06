class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n=len(nums)
        y=[]
        for i in range(2*n):
            y.append(nums[i%n]) 
            #It will return the base index when it complete one round traverse
        return y
       


        