class Solution:
    def calculateTime(self, keyboard: str, word: str) -> int:
        hash_map: Dict[str, int] = {}
        for i, k in enumerate(keyboard): hash_map[k] = i

        time = 0
        prev = 0
        for c in word:
            curr = hash_map[c]
            time += abs(curr - prev)
            prev = curr
        return time
