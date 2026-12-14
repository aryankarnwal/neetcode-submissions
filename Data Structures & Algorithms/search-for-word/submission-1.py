class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        directions = [[-1, 0], [1,0], [0,-1], [0,1]]
        res = False
        def dfs(r, c, cur, path):
            nonlocal res
            
            cur += (board[r][c])
            if cur == word:
                res = True
                return
            if len(cur) > len(word):
                return
            path.add((r,c))
            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or (nr, nc) in path:
                    continue
                
                dfs(nr, nc, cur, path)
            path.remove((r,c))
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    dfs(r, c, "", set())
        
        return res


