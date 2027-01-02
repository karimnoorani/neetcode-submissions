class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        buckets = [[] for _ in range(100001)]
        sorted_array = []
        
        for num in nums:
            buckets[num+50000].append(num)
        
        for bucket in buckets:
            for num in bucket:
                sorted_array.append(num)
        
        return sorted_array
        
        