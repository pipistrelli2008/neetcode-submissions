class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        scounts = {}

        for char in s:
            if char in scounts:
                scounts[char] += 1
            else:
                scounts[char] = 1

        tcounts = {}
        for char in t:
            if char in tcounts:
                tcounts[char] += 1
            else:
                tcounts[char] = 1

        if scounts == tcounts:
            return True

        return False