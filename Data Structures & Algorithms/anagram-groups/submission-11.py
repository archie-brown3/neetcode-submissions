from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)

        for i in range(len(strs)):
            # calculate [0-25] index for each char
            count = [0] * 26
            for char in range(len(strs[i])):
                count[ord(strs[i][char])%26] += 1
            
            seen[tuple(count)].append(strs[i])   #{key:fingerprint,val:word}
            
        answer = []
        for group in seen.values():
            answer.append(group)

        return answer