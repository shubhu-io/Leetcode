from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Step 1: Count frequency of each character
        counts = list(Counter(s).values())
        
        # Step 2: Check how many distinct characters need to be removed
        d = len(counts) - k
        if d <= 0:
            return 0
            
        # Step 3: Sort frequencies in ascending order
        counts.sort()
        
        # Step 4: Sum the d smallest frequencies
        return sum(counts[:d])