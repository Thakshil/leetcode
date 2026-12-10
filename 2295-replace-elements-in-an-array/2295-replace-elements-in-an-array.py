class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        positions = {}

        for index in range(len(nums)):
            positions[nums[index]] = index

        for old, new in operations:
            pos = positions[old]
            nums[pos] = new
            del positions[old]
            positions[new] = pos

        return nums