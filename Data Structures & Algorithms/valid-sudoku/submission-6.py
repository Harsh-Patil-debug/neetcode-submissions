class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        row = defaultdict(set)
        column = defaultdict(set)
        boxes = defaultdict(set)


        for r in range(9):
            for c in range(9):


                val = board[r][c]

                box_set = (r // 3, c // 3)

                if val == ".":
                    continue

                if val in row[r] or val in column[c] or val in boxes[box_set]:
                    return False

                row[r].add(val)
                column[c].add(val)
                boxes[box_set].add(val)

        return True
            