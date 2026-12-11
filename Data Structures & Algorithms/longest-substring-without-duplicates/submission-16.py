
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        l = 0 
        length = 0 
        seen = {}
        highest = 0

        # abcb

        for r in range(len(s)):
            # character has been seen before and is at a previous index
            if s[r] in seen and seen[s[r]] >= l:
                l = seen[s[r]] + 1 

            # initialise a dict with key: character, val: index 
            seen[s[r]] = r 

            current = r - l + 1 # length of contigous array
            highest = max(current, highest)
   


        
        return highest