class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate, count = 0, 0

        for num in nums:
            if count == 0:
                candidate = num
            count += 1 if candidate == num else -1
        
        return candidate

"""
[5,5,1,1,1,5,5]

num = 1
candidate = 1
count = 1

"""