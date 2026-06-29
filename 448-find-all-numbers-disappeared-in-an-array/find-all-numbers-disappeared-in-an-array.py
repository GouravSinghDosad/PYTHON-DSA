class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        
        arr = []
        
        set1 = set(nums)

        for i in range(1, len(nums)+1):

            if i not in set1:
                arr.append(i)

        return arr