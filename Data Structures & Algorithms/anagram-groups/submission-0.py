class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groups = {}

        for i in strs:
            alphabetical = "".join(sorted(i))
            if alphabetical in groups:
                groups[alphabetical].append(i)
            else:
                groups[alphabetical] = [i]
        return list(groups.values())