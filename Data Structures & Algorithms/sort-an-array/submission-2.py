class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        swapped=True
        for j in range(len(nums) - 1):
            if swapped==False:
                break
            swapped=False
            for i in range(len(nums)-1-j):
                if nums[i] > nums[i+1]:
                    swapped=True
                    nums[i], nums[i+1] = nums[i+1], nums[i]

        return nums