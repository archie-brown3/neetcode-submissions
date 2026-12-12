class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # Sliding window pattern 
        l = 0 
        seen = {}
        longest = 0 

        for r in range(len(s)):

            if s[r] in seen and seen[s[r]] >= l:
                # update the left pointer to index of duplicate char? 
                l = seen[s[r]] + 1 

            
            # initialise the dict: {key: char, value: idx}
            seen[s[r]] =  r

            # increase the length of the longest substring

            current = r - l + 1 
            longest = max(current, longest)

        return longest 

            
            
        