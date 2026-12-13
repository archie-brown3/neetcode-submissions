
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # list: {count: int , values: []}
        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        # count how frequently each num occurs
        for n in nums:
            count[n] = 1 + count.get(n, 0)

        for n, c in count.items(): # returns every k,v pair 
            freq[c].append(n)

        res = []
        for i in range(len(freq) - 1, 0, -1): # go backwards through the list
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res


        






