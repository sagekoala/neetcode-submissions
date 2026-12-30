class Solution:
    def areSentencesSimilar(self, sentence1: List[str], sentence2: List[str], similarPairs: List[List[str]]) -> bool:

        # To be similar sentence1 and 2 need to be the same length
        if len(sentence1) != len(sentence2): return False

        similarity_map: Dict[str, Set[str]] = {}
        for pair in similarPairs:
            a, b = pair[0], pair[1]
            if not a in similarity_map: similarity_map[a] = set()
            if not b in similarity_map: similarity_map[b] = set()

            similarity_map[a].add(b)
            similarity_map[b].add(a)

        for a, b in zip(sentence1, sentence2):
            if a == b: continue
            elif not a in similarity_map or b not in similarity_map[a]: return False

        return True