class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums.sort()
        len1 = len(nums)

        for i in range(len1):

            if i == len1-1 and nums[i] == i:
                return len1
            elif nums[i] != i:
                return i
    