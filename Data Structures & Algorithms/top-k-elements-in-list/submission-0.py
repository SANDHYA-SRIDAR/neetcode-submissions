class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        for i in nums:
            if i not in freq:
                freq[i]=1
            else:
                freq[i]+=1
        count=[[] for x in range(len(nums)+1)]   
        for num,f in freq.items():
            count[f].append(num)
        res = []
        for index in range(len(count)-1,0,-1):
            for num  in count[index]:
                res.append(num)
                if len(res)==k:
                    return res