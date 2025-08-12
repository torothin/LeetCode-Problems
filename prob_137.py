class Solution:
    # used a dictionary to count items then iterated through dict to find the
    # single value
    def singleNumber(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        nums_count = {}

        for item in nums:
            if item not in nums_count:
                nums_count[item] = 1
            
            else:
                nums_count[item] += 1

        for key,value in nums_count.items():
            if value == 1:
                return key
