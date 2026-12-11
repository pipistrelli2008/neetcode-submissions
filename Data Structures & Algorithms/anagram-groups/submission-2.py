class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sortedstrings = {}
        for i in strs:
            sortedstring = ''.join(sorted(i))
            if sortedstring not in sortedstrings:
                sortedstrings[sortedstring] = [i]
            else:
                sortedstrings[sortedstring].append(i)
                
        output = []

        for key in sortedstrings:
            output.append(sortedstrings[key])
        return output