class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        
        nums2 = list()
        set1 = set()

        for i in range(len(nums)):
            set1.add(nums[i])

        for j in range(0, len(nums)):
            if j+1 not in set1:
                nums2.append(j+1)
        

        return nums2