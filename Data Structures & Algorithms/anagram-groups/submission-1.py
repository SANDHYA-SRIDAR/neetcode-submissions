class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res = {}
        
        for s in strs:
            # Step 1: Count frequency of each letter 'a' through 'z'
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            
            # Step 2: Convert list to a tuple so it can be a dict key
            key = tuple(count)
            
            # Step 3: Group matching anagrams together
            if key not in res:
                res[key] = []
            res[key].append(s)
            
        return list(res.values())