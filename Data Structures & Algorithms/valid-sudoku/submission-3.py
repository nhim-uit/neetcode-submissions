from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # SOLUTION
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)
        

        for row in range(len(board)):
            for col in range(len(board[0])):
                if board[row][col] == ".":
                    continue

                if board[row][col] in rows[row] or \
                board[row][col] in cols[col] or \
                board[row][col] in squares[(row//3, col//3)]:
                    return False
        
                rows[row].add(board[row][col])
                cols[col].add(board[row][col])
                squares[(row//3, col//3)].add(board[row][col])
                
        return True
                



    def get_grid(self, matrix, row_start, col_start):
        return [row[col_start:col_start + 3] for row in matrix[row_start:row_start + 3]]
        

    def isValidSudoku1(self, board: List[List[str]]) -> bool:
        d1 = {'1': 1, '2': 1, '3': 1, '4': 1, '5': 1, '6': 1, '7': 1, '8': 1, '9':1}
        e1 = d1.copy()
        f = d1.copy()

        for row in range(len(board)):
            d = d1.copy()
            e = e1.copy()
            for col in range(len(board[0])):
                if board[row][col] in d:
                    d[board[row][col]] -= 1
                    # print(f"d = {d}")
                    if d[board[row][col]] < 0:
                        # print("here1")
                        return False

                if board[col][row] in e:
                    e[board[col][row]] -= 1
                    if e[board[col][row]] < 0:
                        # print("here2")
                        return False


        # get grid 3x3
        m = []
        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                grid = self.get_grid(board, r, c)
                m.append(grid)
            
        temp = []
        temp1 = []
        for r in range(len(m)):
            for c in range(len(m[0])):
                value = m[r][c]
              
                for i in value:
                    temp.append(i)
            temp1.append(temp)
            temp = []

        for i in temp1:
            g = f.copy()

            for j in i:
                # print(j)
                if j in g:
                    g[j] -= 1
                    if g[j] < 0:
                        # print("here3")
                        return False   
        
        return True


        