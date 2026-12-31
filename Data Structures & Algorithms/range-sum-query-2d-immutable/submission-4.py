class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        ROWS = len(matrix)
        COLS = len(matrix[0])

        self.array = [[0 for _ in range(COLS)] for _ in range(ROWS)]
        
        for r in range(ROWS):
            for c in range(COLS):
                self.array[r][c] += matrix[r][c]
                
                if r > 0:
                    self.array[r][c] += self.array[r - 1][c]
                
                if c > 0:
                    self.array[r][c] += self.array[r][c - 1]
                
                if r > 0 and c > 0:
                    self.array[r][c] -= self.array[r - 1][c - 1]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        total = self.array[row2][col2]

        if row1 > 0:
            total -= self.array[row1 - 1][col2] 

        if col1 > 0:
            total -= self.array[row2][col1 - 1]
        
        if row1 > 0 and col1 > 0:
            total += self.array[row1 - 1][col1 - 1]

        return total


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)