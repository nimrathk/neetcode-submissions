class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        nums = dict()

        for i in range(len(numbers)):
            look_for = target - numbers[i]
            if look_for in nums:
                return [nums[look_for] + 1, i + 1]
            else:
                nums[numbers[i]] = i