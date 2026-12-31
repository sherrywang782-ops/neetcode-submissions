class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """ Given an array of integers nums and an integer target, return the indices i and j such that nums[i] + nums[j] == target and i != j.

            You may assume that every input has exactly one pair of indices i and j that satisfy the condition.
            
            Return the answer with the smaller index first.
            
            Example 1:
            
            Input: 
            nums = [3,4,5,6], target = 7
            
            Output: [0,1]
        """
        diff_to_index = {}
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in diff_to_index and diff_to_index[complement] != i:
                if i < diff_to_index[complement]:
                    return [i, diff_to_index[complement]]
                else:
                    return [diff_to_index[complement], i]
            diff_to_index[nums[i]] = i        
