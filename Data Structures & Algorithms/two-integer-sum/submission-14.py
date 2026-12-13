from collections import defaultdict

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        seen = defaultdict(int)
        difference = 0
        answer = 0, 0 


        for i in range(len(nums)):
            current = nums[i]

            difference = target - current


            # check that indexes are unique and i > 
            if difference in seen:
                # print(i, seen[difference])
                print(seen)
                answer = i, seen[difference]
                
            seen[nums[i]] = i 
            
        return sorted(answer)
            
            
        
