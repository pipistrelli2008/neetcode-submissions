class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numfrequency = {}        
        for i in range(len(nums)):
            if nums[i] in numfrequency:
                numfrequency[nums[i]] += 1
            else:
                numfrequency[nums[i]] = 1

        frequency = sorted(numfrequency, key = lambda x: numfrequency[x], reverse = True)
        if len(frequency) == 1:
            return frequency
        return frequency[:k]