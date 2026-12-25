class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for index in range(len(nums)):
            nums[index] = [nums[index], index]
        
        nums.sort()
        left, right = 0, len(nums)-1
        while left < right:
            if nums[left][0] + nums[right][0] == target:
                return [min(nums[left][1], nums[right][1]), max(nums[left][1], nums[right][1])]
            
            if nums[left][0] + nums[right][0] < target:
                left += 1
            else:
                right -= 1

        return -1