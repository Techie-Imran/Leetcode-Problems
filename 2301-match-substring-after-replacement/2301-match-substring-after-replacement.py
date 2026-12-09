class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        maps = defaultdict(set)
        for old, new in mappings:
            maps[old].add(new)
        n, m = len(s), len(sub)
        for i in range(n-m+1):
            match = True
            for j in range(m):
                if s[i+j] != sub[j] and s[i+j] not in maps[sub[j]]:
                    match = False
                    break
            if match:
                return True
        return False