class Solution:
    """ Design an algorithm to encode a list of strings to a string. 
    The encoded string is then sent over the network and is decoded 
    back to the original list of strings.
    """

    def encode(self, strs: List[str]) -> str:
        result = ''.join(f'{len(s)}#{s}' for s in strs)  
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = i
            # find end of the number
            while s[j] != '#':
                j += 1   
            length = int(s[i: j]) # handles multiple digits
            end_index = j + 1 + length
            result.append(s[j + 1: end_index])
            i = end_index # skips over the string
        return result 
             
