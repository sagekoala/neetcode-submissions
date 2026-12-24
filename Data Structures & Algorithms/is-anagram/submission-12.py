class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        ''' Anagram if count for each char in s and t, respectively, is same'''
        
        if len(s) != len(t):
            return False

        count = {}

        # Second thought have one dictionary to count chars in s (key=char : val=count)
        # Then loop through the other str, check val at dict[c] - 1 ... if less than 0, return False
        for c in s:
            if c in count:
                count[c] += 1
            else:
                count[c] = 1
        
        for c in t:
            if c not in count:
                return False
            elif count[c] - 1 < 0:
                return False
            else:
                count[c] -= 1
        
        return True


        
