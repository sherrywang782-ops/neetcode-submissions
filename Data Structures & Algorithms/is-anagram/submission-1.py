class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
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
                   
        