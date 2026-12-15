class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        
        last_index = {}
        for i, letter in enumerate(s):
            last_index[letter] = i
        
        size, last = 0, 0
        sizes = []
        for i, ch in enumerate(s):
            size += 1
            last = max(last, last_index[ch])
            if last == i:
                sizes.append(size)
                size = 0

        return sizes
                
        