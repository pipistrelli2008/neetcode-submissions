class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        alreadyseen = set()
        for i in range(len(nums)):
            if nums[i] in alreadyseen:
                return True
            alreadyseen.add(nums[i])
        return False