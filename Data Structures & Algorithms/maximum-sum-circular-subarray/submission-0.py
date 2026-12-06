class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        maxcurr=nums[0]
        mincurr=nums[0]
        maximum=nums[0]
        minimum=nums[0]
       
        for i in range(1,len(nums)):
            
            maxcurr=max(nums[i],maxcurr+nums[i])
            maximum=max(maxcurr,maximum)
            mincurr=min(nums[i],mincurr+nums[i])
            minimum=min(mincurr,minimum)
        total=sum(nums)
        if maximum<0:
            return maximum
        return max(maximum,total-minimum)


            