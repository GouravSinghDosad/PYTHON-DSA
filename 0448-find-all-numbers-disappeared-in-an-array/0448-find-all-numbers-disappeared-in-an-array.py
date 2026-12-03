class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        
        nums2 = []
        set1 = set()

        for i in range( len(nums)):
            set1.add(nums[i])


        for j in range(1, len(nums)+1):
            if j not in set1:
                nums2.append(j)
        
        return nums2