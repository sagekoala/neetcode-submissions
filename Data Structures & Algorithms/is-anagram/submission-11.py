class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False

        s_dict, t_dict = {}, {}

        # First thought have two dictionaries with letter counts
        # Loop through each string and add char to dict (key=char : val=count)
        for c in s:
            if c in s_dict:
                s_dict[c] += 1
            else:
                s_dict[c] = 1

        for c in t:
            if c in t_dict:
                t_dict[c] += 1
            else:
                t_dict[c] = 1

        return s_dict == t_dict
        
