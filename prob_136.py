class Solution:
    # O^2?  Could be better by just comparing left and right and updating left
    def singleNumber(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        sorted_nums = sorted(nums)
        
        single_value = sorted_nums[0]

        for i in range(len(sorted_nums)):
            count = sorted_nums.count(single_value)
            if(count == 1):
                return single_value
        
            single_value = sorted_nums[i+count-1]

        return single_value
