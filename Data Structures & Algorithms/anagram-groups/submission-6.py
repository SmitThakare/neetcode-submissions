class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict1=dict()
        for st in strs:
            s= str(sorted(st))
            if s in dict1:
                dict1[s].append(st)
            else:
                dict1[s]=[st]
        return list(dict1.values())