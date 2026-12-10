class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        self.prevRow = [0] * n
        for r in range(m-1, -1, -1):
            self.currRow = [0] * n
            self.currRow[n-1] = 1
            for c in range(n-2,-1,-1):
                self.currRow[c] = self.currRow[c+1] + self.prevRow[c]
            self.prevRow = self.currRow
        
        return self.prevRow[0]



        