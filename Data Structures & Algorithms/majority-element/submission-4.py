class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate = nums[0]
        count = 1

        for num in nums[1:]:
            count += 1 if num == candidate else -1
            if count < 0:
                candidate = num
                count = 1
        
        return candidate

"""
[5,5,1,1,1,5,5]

num = 1
candidate = 1
count = 1

"""