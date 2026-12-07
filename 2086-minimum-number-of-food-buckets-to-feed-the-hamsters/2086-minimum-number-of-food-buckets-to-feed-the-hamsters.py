class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        bucket = 0
        i = 0
        while i < n:
            if hamsters[i] == 'H':
                if i+1 < n and hamsters[i+1] == '.':
                    bucket += 1
                    i += 3
                    continue
                if i-1 >= 0 and hamsters[i-1] == '.':
                    bucket += 1
                    i += 1
                    continue
                return -1
            i += 1
        return bucket
