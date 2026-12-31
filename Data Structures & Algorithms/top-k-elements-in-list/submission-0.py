class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """ Given an integer array nums and an integer k, return the k most frequent elements within the array.

            The input may be unsorted. The answer is guaranteed to be unique.
            
            You may return the output in any order.
            
            Example 1:
            
            Input: nums = [1,2,2,3,3,3], k = 2
            
            Output: [2,3]
        """
        seen = {} # num to number of appearance
        for num in nums: 
            if num not in seen:
                seen[num] = 1
            else:
                seen[num] += 1    
        frequency = sorted(seen.values()) 
        max_frequencies = frequency[-k:] 
        result = []
        for num, frequency in seen.items():
            if frequency in max_frequencies:
                result.append(num)
        return result        
