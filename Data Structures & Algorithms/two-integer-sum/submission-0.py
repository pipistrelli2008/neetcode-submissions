class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seennums = {}
        for i in range(len(nums)):
            num2 = target - nums[i]
            if num2 in seennums:
                return [seennums[num2], i]
            seennums[nums[i]] = i