class Solution:
    def canPermutePalindrome(self, s: str) -> bool:
        freq_map: Dict[str, int] = {}
        for c in s:
            if not c in freq_map:
                freq_map[c] = 0
            freq_map[c] += 1
        
        odd_count = 0
        for c in freq_map:
            if freq_map[c] % 2 != 0: odd_count += 1
        
        if odd_count > 1: return False
        return True
