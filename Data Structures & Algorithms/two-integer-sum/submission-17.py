class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for index in range(len(nums)):
            nums[index] = [nums[index], index]
        
        nums.sort()
        for left in range(len(nums)-1):
            for right in range(len(nums)-1, left, -1):
                total = nums[left][0]+nums[right][0]
                
                if total < target:
                    break
                
                if total == target:
                    return sorted([nums[left][1], nums[right][1]])
        
        return -1