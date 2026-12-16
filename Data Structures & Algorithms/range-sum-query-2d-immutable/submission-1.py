class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        #m rep matrix, sm rep sum matrix and r rep row; c rep col
        row = len(matrix)
        col = len(matrix[0])
        self.m = matrix
        self.sm = [[0]*col for _ in range(row)]
        for r in range(row):
            print(r)
            for c in range(col):
                x = self.sm[r-1][c] if r > 0 else 0
                y = self.sm[r][c-1] if c > 0 else 0 
                z = self.sm[r-1][c-1] if (r>0 and c>0) else 0

                self.sm[r][c] = x + y - z + self.m[r][c]
        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        s = self.sm[row2][col2] - (self.sm[row1-1][col2] if row1>0 else 0) - (self.sm[row2][col1-1] if col1 >0 else 0) + (self.sm[row1-1][col1-1] if row1>0 and col1>0 else 0)
        return s