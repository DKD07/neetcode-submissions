class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res=defaultdict(list)
        for i in strs:
            x="".join(sorted(i))
            res[x].append(i)
        return list(res.values())