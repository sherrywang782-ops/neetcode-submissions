class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff_to_index = {}
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in diff_to_index and diff_to_index[complement] != i:
                if i < diff_to_index[complement]:
                    return [i, diff_to_index[complement]]
                else:
                    return [diff_to_index[complement], i]
            diff_to_index[nums[i]] = i        
