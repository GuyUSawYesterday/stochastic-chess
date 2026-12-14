

PIECES = {"pawn", "rook", "bishop", "knight", "queen", "king"}

class Game:

    def __init__(self):

        # set turn
        self.turn = "white" # must be "white" or "black"

        # set score dictionary, each color contains a list captured pieces from the other colors
        self.captured_pieces = {"white": [], "black": []}

        # initialize board
        self.board = [[None]*8 for _ in range(8)]

        # set board
        self.set_board()

    def move_piece(self, from_pos, to_pos):

        # ensure positions are on board
        if from_pos[0] < 0 or from_pos[0] > 7 or from_pos[1] < 0 or from_pos[1] > 7:
            raise ValueError("invalid board position")

        if to_pos[0] < 0 or to_pos[0] > 7 or to_pos[1] < 0 or to_pos[1] > 7:
            raise ValueError("invalid board position")

        # ensure there is a piece in the current position
        if self.board[from_pos[0]][from_pos[1]] is None:
            raise ValueError("no piece in current position")

        piece = self.board[from_pos[0]][from_pos[1]]
        
        # ensure correct turns
        if self.turn != piece.color:
            raise ValueError("invalid turn")

        # dictionary of move validity checking helper functions
        checks = {
            "pawn": self.valid_pawn_move,
            "rook": self.valid_rook_move,
            "knight": self.valid_knight_move,
            "bishop": self.valid_bishop_move,
            "queen": self.valid_queen_move,
            "king": self.valid_king_move
        }

        # check move
        if not checks[piece.kind](from_pos, to_pos):
            raise ValueError(f"invalid {piece.kind} move")

        # check whether king is in check (CAN DEPEND ON WHAT SPACE GETS EMPTIED -> NEED from_pos)
        if not self.king_is_safe(from_pos, to_pos):
            raise ValueError("king is not safe")

        # update board
        captured_piece = self.board[to_pos[0]][to_pos[1]]
        self.board[from_pos[0]][from_pos[1]] = None
        self.board[to_pos[0]][to_pos[1]] = piece

        # add piece to captured list
        if captured_piece is not None:
            self.captured_pieces[self.turn].append(captured_piece)

        # swap turns
        if self.turn == "white":
            self.turn = "black"

        else:
            self.turn = "white"

        return captured_piece


    def set_board(self):

        # pawns
        for i in range(8):
            self.board[1][i] = Piece("pawn", "white")
            self.board[6][i] = Piece("pawn", "black")

        # rooks
        self.board[0][0] = Piece("rook", "white")
        self.board[0][7] = Piece("rook", "white")
        self.board[7][0] = Piece("rook", "black")
        self.board[7][7] = Piece("rook", "black")

        # knights
        self.board[0][1] = Piece("knight", "white")
        self.board[0][6] = Piece("knight", "white")
        self.board[7][1] = Piece("knight", "black")
        self.board[7][6] = Piece("knight", "black")
        
        # bishops
        self.board[0][2] = Piece("bishop", "white")
        self.board[0][5] = Piece("bishop", "white")
        self.board[7][2] = Piece("bishop", "black")
        self.board[7][5] = Piece("bishop", "black")

        # queens
        self.board[0][3] = Piece("queen", "white")
        self.board[7][3] = Piece("queen", "black")

        # kings
        self.board[0][4] = Piece("king", "white")
        self.board[7][4] = Piece("king", "black")

    def valid_pawn_move(self, from_pos, to_pos):

        color = self.board[from_pos[0]][from_pos[1]].color
        destination = self.board[to_pos[0]][to_pos[1]]

        if color == "white":

            if destination is not None and destination.color == "black" \
                    and (to_pos[0] - from_pos[0] == 1) and (abs(to_pos[1] - from_pos[1]) == 1):
                return True

            if destination is None and (to_pos[0] - from_pos[0] == 1) and (to_pos[1] - from_pos[1] == 0):
                return True

            if from_pos[0] == 1 and (to_pos[0] - from_pos[0] == 2) and (to_pos[1] - from_pos[1] == 0) \
                    and destination is None and self.board[to_pos[0]-1][to_pos[1]] is None:
                return True
        
        else:
            if destination is not None and destination.color == "white" \
                    and (to_pos[0] - from_pos[0] == -1) and (abs(to_pos[1] - from_pos[1]) == 1):
                return True

            if destination is None and (to_pos[0] - from_pos[0] == -1) and (to_pos[1] - from_pos[1] == 0):
                return True
            
            if from_pos[0] == 6 and (to_pos[0] - from_pos[0] == -2) and (to_pos[1] - from_pos[1] == 0) \
                    and destination is None and self.board[to_pos[0]+1][to_pos[1]] is None:
                return True

        return False

    def valid_rook_move(self, from_pos, to_pos):

        color = self.board[from_pos[0]][from_pos[1]].color
        destination = self.board[to_pos[0]][to_pos[1]]

        if abs(to_pos[0] - from_pos[0]) > 0 and abs(to_pos[1] - from_pos[1]) > 0:
            return False

        if from_pos == to_pos:
            return False

        axis = "horizontal"

        if abs(to_pos[0] - from_pos[0]) > 0:
            axis = "vertical"

        if color == "white":

            if axis == "horizontal":

                step = 1

                if (from_pos[1] > to_pos[1]):
                    step = -1

                for i in range(from_pos[1]+step, to_pos[1], step):
                    
                    if self.board[from_pos[0]][i] is not None:
                        return False

                if destination is not None:

                    if destination.color == "white":
                        return False

                    else:
                        return True

                else:
                    return True
                    
            else:

                step = 1

                if (from_pos[0] > to_pos[0]):
                    step = -1

                for i in range(from_pos[0]+step, to_pos[0], step):

                    if self.board[i][from_pos] is not None:
                        return False

                if destination is not None:

                    if destination.color == "white":
                        return False

                    else:
                        return True

                else:
                    return True

        else:

            if axis == "horizontal":
            
                step = 1

                if (from_pos[1] > to_pos[1]):
                    step = -1

                for i in range(from_pos[1]+step, to_pos[1], step):
                    
                    if self.board[from_pos[0]][i] is not None:
                        return False

                if destination is not None:

                    if destination.color == "black":
                        return False

                    else:
                        return True

                else:
                    return True
                    
            else:

                step = 1

                if (from_pos[0] > to_pos[0]):
                    step = -1

                for i in range(from_pos[0]+step, to_pos[0], step):

                    if self.board[i][from_pos[1]] is not None:
                        return False

                if destination is not None:

                    if destination.color == "black":
                        return False

                    else:
                        return True

                else:
                    return True

    def valid_knight_move(self, from_pos, to_pos):

        color = self.board[from_pos[0]][from_pos[1]].color
        destination = self.board[to_pos[0]][to_pos[1]]

        if (abs(to_pos[0] - from_pos[0]) == 2) and (abs(to_pos[1] - from_pos[1]) == 1):

            return destination is None or destination.color != color

        if (abs(to_pos[0] - from_pos[0]) == 1) and (abs(to_pos[1] - from_pos[1]) == 2):

            return destination is None or destination.color != color

        return False

    def valid_bishop_move(self, from_pos, to_pos):
        
        color = self.board[from_pos[0]][from_pos[1]].color
        destination = self.board[to_pos[0]][to_pos[1]]

        if from_pos == to_pos:
            return False

        axis = None

        if (abs(to_pos[0] - from_pos[0]) == abs(to_pos[1] - from_pos[1])):

            if ((to_pos[0] - from_pos[0] > 0) and (to_pos[1] - from_pos[1] > 0)) \
                    or ((to_pos[0] - from_pos[0] < 0) and (to_pos[1] - from_pos[1] < 0)):
                axis = "right_diagonal"

            else:
                axis = "left_diagonal"

        else:
            return False

        if color == "white":

            if axis == "right_diagonal":

                step = 1
                                
                if (from_pos[0] > to_pos[0]):
                    step = -1

                for i in range(from_pos[0]+step, to_pos[0], step):

                    col = from_pos[1] + (i - from_pos[0])
                    
                    if self.board[i][col] is not None:
                        return False

                if destination is not None:

                    if destination.color == "white":
                        return False

                    else:
                        return True

                else:
                    return True

            else:

                step = 1
                                                
                if (from_pos[0] > to_pos[0]):
                    step = -1

                for i in range(from_pos[0]+step, to_pos[0], step):

                    col = from_pos[1] - (i - from_pos[0])
                    
                    if self.board[i][col] is not None:
                        return False

                if destination is not None:

                    if destination.color == "white":
                        return False

                    else:
                        return True

                else:
                    return True

        else:

            if axis == "right_diagonal":
            
                step = 1
                                
                if (from_pos[0] > to_pos[0]):
                    step = -1

                for i in range(from_pos[0]+step, to_pos[0], step):

                    col = from_pos[1] + (i - from_pos[0])
                    
                    if self.board[i][col] is not None:
                        return False

                if destination is not None:

                    if destination.color == "black":
                        return False

                    else:
                        return True

                else:
                    return True

            else:

                step = 1
                                                
                if (from_pos[0] > to_pos[0]):
                    step = -1

                for i in range(from_pos[0]+step, to_pos[0], step):

                    col = from_pos[1] - (i - from_pos[0])
                    
                    if self.board[i][col] is not None:
                        return False

                if destination is not None:

                    if destination.color == "black":
                        return False

                    else:
                        return True

                else:
                    return True

    def valid_queen_move(self, from_pos, to_pos):

        color = self.board[from_pos[0]][from_pos[1]].color
        destination = self.board[to_pos[0]][to_pos[1]]

        if from_pos == to_pos:
            return False

        axis = None

        if (to_pos[0] - from_pos[0] == 0) and (abs(to_pos[1] - from_pos[1]) > 0):
            axis = "horizontal"

        elif (abs(to_pos[0] - from_pos[0]) > 0) and (to_pos[1] - from_pos[1] == 0):
            axis = "vertical"

        elif (abs(to_pos[0] - from_pos[0]) == abs(to_pos[1] - from_pos[1])):

            if ((to_pos[0] - from_pos[0] > 0) and (to_pos[1] - from_pos[1] > 0)) \
                    or ((to_pos[0] - from_pos[0] < 0) and (to_pos[1] - from_pos[1] < 0)):
                axis = "right_diagonal"

            else:
                axis = "left_diagonal"

        else:
            return False


        if color == "white":

            if axis == "horizontal":

                step = 1

                if (from_pos[1] > to_pos[1]):
                    step = -1

                for i in range(from_pos[1]+step, to_pos[1], step):
                    
                    if self.board[from_pos[0]][i] is not None:
                        return False

                if destination is not None:

                    if destination.color == "white":
                        return False

                    else:
                        return True

                else:
                    return True
                    
            elif axis == "vertical":

                step = 1

                if (from_pos[0] > to_pos[0]):
                    step = -1

                for i in range(from_pos[0]+step, to_pos[0], step):

                    if self.board[i][from_pos[1]] is not None:
                        return False

                if destination is not None:

                    if destination.color == "white":
                        return False

                    else:
                        return True

                else:
                    return True

            elif axis == "right_diagonal":

                step = 1
                
                if (from_pos[0] > to_pos[0]):
                    step = -1

                for i in range(from_pos[0]+step, to_pos[0], step):

                    col = from_pos[1] + (i - from_pos[0])
                    
                    if self.board[i][col] is not None:
                        return False

                if destination is not None:

                    if destination.color == "white":
                        return False

                    else:
                        return True

                else:
                    return True

            else:

                step = 1
                                
                if (from_pos[0] > to_pos[0]):
                    step = -1

                for i in range(from_pos[0]+step, to_pos[0], step):

                    col = from_pos[1] - (i - from_pos[0])

                    if self.board[i][col] is not None:
                        return False

                if destination is not None:

                    if destination.color == "white":
                        return False

                    else:
                        return True

                else:
                    return True

        else:

            if axis == "horizontal":
            
                step = 1

                if (from_pos[1] > to_pos[1]):
                    step = -1

                for i in range(from_pos[1]+step, to_pos[1], step):
                    
                    if self.board[from_pos[0]][i] is not None:
                        return False

                if destination is not None:

                    if destination.color == "black":
                        return False

                    else:
                        return True

                else:
                    return True
                    
            elif axis == "vertical":

                step = 1

                if (from_pos[0] > to_pos[0]):
                    step = -1

                for i in range(from_pos[0]+step, to_pos[0], step):

                    if self.board[i][from_pos[1]] is not None:
                        return False

                if destination is not None:

                    if destination.color == "black":
                        return False

                    else:
                        return True

                else:
                    return True

            elif axis == "right_diagonal":
            
                step = 1
                
                if (from_pos[0] > to_pos[0]):
                    step = -1

                for i in range(from_pos[0]+step, to_pos[0], step):

                    col = from_pos[1] + (i - from_pos[0])
                    
                    if self.board[i][col] is not None:
                        return False

                if destination is not None:

                    if destination.color == "black":
                        return False

                    else:
                        return True

                else:
                    return True

            else:

                step = 1
                                
                if (from_pos[0] > to_pos[0]):
                    step = -1

                for i in range(from_pos[0]+step, to_pos[0], step):

                    col = from_pos[1] - (i - from_pos[0])

                    if self.board[i][col] is not None:
                        return False

                if destination is not None:

                    if destination.color == "black":
                        return False

                    else:
                        return True

                else:
                    return True

    def valid_king_move(self, from_pos, to_pos):

        color = self.board[from_pos[0]][from_pos[1]].color
        destination = self.board[to_pos[0]][to_pos[1]]
        

        if color == "white":

            if (abs(to_pos[0] - from_pos[0]) == 1) and (to_pos[1] - from_pos[1] == 0):

                if destination is None or destination.color == "black":
                    return True

            if (to_pos[0] - from_pos[0] == 0) and (abs(to_pos[1] - from_pos[1]) == 1):

                if destination is None or destination.color == "black":
                    return True

            if (abs(to_pos[0] - from_pos[1]) == 1) and (abs(to_pos[1] - from_pos[1]) == 1):

                if destination is None or destination.color == "black":
                    return True

        else:

            if (abs(to_pos[0] - from_pos[0]) == 1) and (to_pos[1] - from_pos[1] == 0):
            
                if destination is None or destination.color == "white":
                        return True
    
            if (to_pos[0] - from_pos[0] == 0) and (abs(to_pos[1] - from_pos[1]) == 1):

                if destination is None or destination.color == "white":
                    return True

            if (abs(to_pos[0] - from_pos[1]) == 1) and (abs(to_pos[1] - from_pos[1]) == 1):

                if destination is None or destination.color == "white":
                    return True

        return False

    # checks whether ot not king is in check
    def king_is_safe(self, to_pos):
        pass


class Piece:

    def __init__(self, kind, color):

        self.kind = kind
        self.color = color



