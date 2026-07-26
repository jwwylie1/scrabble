from ospd import word_set, letter_vals

class Game:
    BOARD_SIZE = 15
    
    def __init__(self):
        self.board = [
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
        ]
        
        self.prev_board = [
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
            ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""],
        ]

        self.letter_mult = [
            [1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1],
            [1, 1, 1, 1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1, 1, 2, 1, 2, 1, 1, 1, 1, 1, 1],
            [2, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 2],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1],
            [1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1],
            [1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1],
            [1, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 2, 1, 1],
            [1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 3, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [2, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 2],
            [1, 1, 1, 1, 1, 1, 2, 1, 2, 1, 1, 1, 1, 1, 1], 
            [1, 1, 1, 1, 1, 3, 1, 1, 1, 3, 1, 1, 1, 1, 1],
            [1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1],
        ]

        self.word_mult = [
            [3, 1, 1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1, 3],
            [1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1],
            [1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1],
            [1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1],
            [1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [3, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 3],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1],
            [1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1],
            [1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1],
            [1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1],
            [3, 1, 1, 1, 1, 1, 1, 3, 1, 1, 1, 1, 1, 1, 3],
        ]

    def _check_down_word(self, r, c):
        word = ""
        while r < len(self.board) and self.board[r][c] != "":
            word += self.board[r][c]
            r += 1
        return word in word_set

    def _check_across_word(self, r, c):
        word = ""
        while c < len(self.board[0]) and self.board[r][c] != "":
            word += self.board[r][c]
            c += 1
        return word in word_set
    
    def _find_down_word(self, r, c):
        top, bottom = r, r
        while top >= 0 and self.board[top][c] != "":
            top -= 1   
        while bottom < len(self.board) and self.board[bottom][c] != "":
            bottom += 1
            
        # because we moved top to an empty spot
        top += 1
        # we do not need to do this for bottom since we range(inc, excl)
        
        if bottom-top == 1:
            # 1 letter word, not real
            return (None, )
        return ("down", c, range(top, bottom))
    
    def _find_across_word(self, r, c):
        left, right = c, c
        while left >= 0 and self.board[r][left] != "":
            left -= 1   
        while right < len(self.board) and self.board[r][right] != "":
            right += 1
            
        # because we moved left to an empty spot
        left += 1
        # we do not need to do this for right since we range(inc, excl)
        
        if right-left == 1:
            # 1 letter word, not real
            return (None, )
        return ("across", r, range(left, right))
        

    def check_board_validity(self):
        for r in range(len(self.board)):
            for c in range(len(self.board[0])):
                if self.board[r][c] != "" and (r==0 or self.board[r-1][c] == "") and (r!=len(self.board)-1 and self.board[r+1][c] != "") and not self._check_down_word(r, c):
                    return False
                if self.board[r][c] != "" and (c==0 or self.board[r][c-1] == "") and (c!=len(self.board)-1 and self.board[r][c+1] != "") and not self._check_across_word(r, c):
                    return False
        return True
    
    def get_word_score(self):
        """ we do not care about validity here, that is for
        self.check_board_validity()"""
        # Format: tuple(direction or None, row/col, range [inc, exc])
        words_played = set()
        total_score = 0
        for r in range(len(self.board)):
            for c in range(len(self.board[0])):
                if self.board[r][c] != self.prev_board[r][c]:
                    words_played.add(self._find_down_word(r,c))
                    words_played.add(self._find_across_word(r,c))
                    
        # calculate each score
        for word_range in words_played:
            if not word_range[0]:
                continue
            if word_range[0] == "down":
                c = word_range[1]
                word_mult = 1
                word_score = 0
                for r in word_range[2]:
                    word_mult *= self.word_mult[r][c]
                    word_score += letter_vals[self.board[r][c]]*self.letter_mult[r][c]
                total_score += word_score*word_mult
            elif word_range[0] == "across":
                r = word_range[1]
                word_mult = 1
                word_score = 0
                for c in word_range[2]:
                    word_mult *= self.word_mult[r][c]
                    word_score += letter_vals[self.board[r][c]]*self.letter_mult[r][c]
                total_score += word_score*word_mult
            
        return total_score
            
        
        

if __name__ == "__main__":
    my_game = Game()
    print(my_game.get_word_score())