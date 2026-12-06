class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.ROWS = len(matrix)
        self.COLS = len(matrix[0])
        self.pre = [[0 for _ in range(self.COLS+1)] for _ in range(self.ROWS+1)] 

        for r in range(self.ROWS):
            prefix = 0
            for c in range(self.COLS): # calculate the sum for given (i,j) in our matrix at (i+1,j+1)
                prefix += matrix[r][c] # get the sum for current row
                above = self.pre[r][c+1] # get above sum from our pre matrix (1 indexed)
                self.pre[r+1][c+1] = prefix + above

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1, col1, row2, col2 = row1+1, col1+1, row2+1, col2+1 # 1 indexed

        whole = self.pre[row2][col2]
        left = self.pre[row2][col1-1]
        above = self.pre[row1-1][col2]
        topleft = self.pre[row1-1][col1-1]
        return whole - left - above + topleft


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)