class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """ Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.

            Two strings are anagrams if they contain the same characters, with each character appearing the same number of times, regardless of order.
            
            
            Example 1:
            
            Input: s = "racecar", t = "carrace"
            
            Output: true
        """
        ch_to_count = {}
        for ch in s:
            if ch not in ch_to_count:
                ch_to_count[ch] = 1
            else:
                ch_to_count[ch] += 1 
        for ch in t:
            if ch not in ch_to_count or ch_to_count[ch] == 0:
                return False
            ch_to_count[ch] -= 1
        for ch in ch_to_count:
            if ch_to_count[ch] != 0:
                return False
        return True
                   
        
