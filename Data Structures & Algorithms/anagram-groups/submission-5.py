class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        hashmap: dict[str, list[str]] = {} 
        
        # Loop through strings, sort str, check if sorted str in hashmap, append original str to hashmap
        for s in strs:
            sorted_s = "".join(sorted(s))
            if sorted_s not in hashmap:
                hashmap[sorted_s] = []
            hashmap[sorted_s].append(s)

        # Add the vals (list[str]) from hashmap to solution list
        solution = []
        for key, val in hashmap.items():
            solution.append(val)
        return solution

        