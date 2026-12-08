class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        
        nums.sort()
        for i in range(len(nums)):
                if nums[i] != i:
                    return i
                elif nums[i] == i and i == len(nums)-1:
                    return len(nums)
