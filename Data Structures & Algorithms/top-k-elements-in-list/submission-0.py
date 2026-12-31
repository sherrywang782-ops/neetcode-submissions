class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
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
