from collections import defaultdict
    # naieve solution

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
            
        counts = defaultdict(int)

        # initialise a list of counts/value
        for i in range(len(nums)):
            counts[nums[i]] += 1
        
        # find top k frequent elements 
        # print(counts)
        sorted_keys = sorted(counts, key = lambda x: counts[x])

        
        return sorted_keys[-k:]
            


        