class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        ROWS, COLS = len(matrix), len(matrix[0])    # number of rows and columns in the matrix

        # "total so far" grid, one row and one column bigger than the matrix
        # the extra zeros on the top and left are a safety border, so lookups never go out of bounds
        self.sumMat = [[0] * (COLS + 1) for r in range(ROWS + 1)]

        for r in range(ROWS):                       # go through the matrix row by row
            prefix = 0                              # sum of THIS row only, reset for every new row
            for c in range(COLS):                   # go through each cell in the row, left to right
                prefix += matrix[r][c]              # add the current number to this row's running sum
                above = self.sumMat[r][c + 1]       # total of everything above this cell (already computed)

                # this cell's total = this row so far + everything above
                # the +1s are because sumMat is shifted by one (the border)
                self.sumMat[r + 1][c + 1] = prefix + above


    def sumRegion(self, r1: int, c1: int, r2: int, c2: int) -> int:
        # shift the coordinates by 1, because sumMat has the extra border
        r1, c1, r2, c2 = r1 + 1, c1 + 1, r2 + 1, c2 + 1

        bottomRight = self.sumMat[r2][c2]           # total of everything from the top-left corner down to the rectangle's bottom-right
        above = self.sumMat[r1 - 1][c2]             # total of the strip above the rectangle (to be removed)
        left = self.sumMat[r2][c1 - 1]              # total of the strip to the left of the rectangle (to be removed)
        topLeft = self.sumMat[r1 - 1][c1 - 1]       # corner that was removed twice, so it gets added back once

        return bottomRight - above - left + topLeft # big total - top strip - left strip + double-removed corner
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)