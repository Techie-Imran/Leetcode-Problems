class Solution:
    def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
        rank = {}
        rows = len(mat)
        cols = len(mat[0])
        
        for i in range(rows):
            cnt = 0
            for j in range(cols):
                if mat[i][j] == 1:
                    cnt += 1
            rank[i] = cnt
            
        desc = dict(sorted(rank.items(), key=lambda item: item[1]))
        return list(desc.keys())[:k]