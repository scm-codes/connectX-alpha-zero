import numpy as np  
import pygame
import sys
from typing import Optional
import warnings

class ConnectX:
    """ ConnectX """

    def __init__(self, rows: int = 6, cols: int = 7, connect_len: int = 4) -> None:
        self.rows = rows
        self.cols = cols
        self.board = np.zeros((rows, cols))
        self.current_player = 1
        self.current_move: Optional[tuple[int,int]] = None
        self.win_check_dir = [(1,0), (0,1), (1,1), (-1,-1)]
        self.connect_len = connect_len
        self.win_dir_len = self.connect_len - 1
        self.game_completed = False
        
    def reset(self) -> None:
        self.board = np.zeros((self.rows, self.cols))
        self.current_player = 1
        self.current_move = None
        self.game_completed = False

    def print_board(self) -> None:
        print(np.flip(self.board, 0))
    
    def switch_player(self) -> None: 
        if self.current_player == 1: 
            self.current_player = 2
        else:
            self.current_player = 1

    def is_valid_move(self, col: int) -> bool:
        if self.board[self.rows - 1][col] != 0:
            return False
        else:
            return True
            
    def get_valid_moves(self) -> list:
        valid_moves = []
        for col in range(self.cols):
            valid_moves.append(self.is_valid_move(col))
        return valid_moves

    def get_next_open_row(self, col: int) -> Optional[int]: 
        for row in range(self.rows):
            if self.board[row][col] == 0:
                return row
        return None
            
    def move(self, col: int) -> None:
        row = self.get_next_open_row(col)
        if row is not None:
            self.board[row][col] = self.current_player
            self.current_move = (row,col)
        else:
            warnings.warn("Entered column is full")

    def is_winning_move(self) -> bool:
        
        if self.current_move is not None:
            (row, col) = self.current_move 

            for (row_dir, col_dir) in self.win_check_dir:
                streak = 0
                for loc in range(-self.win_dir_len, self.win_dir_len + 1):
                    row_loc = row + loc*row_dir
                    col_loc = col + loc*col_dir
                    if (row_loc < 0) or (row_loc > self.rows-1) or (col_loc < 0) or (col_loc > self.cols-1):
                        streak = 0
                    else:
                        if self.board[row_loc][col_loc] == self.current_player:
                            streak += 1
                            if streak == self.connect_len: 
                                self.game_completed = True
                                return True
                        else:
                            streak = 0         
        return False

    
def main() -> None:
    board = ConnectX()

    pygame.init()
    square_size = 100
    width = board.cols * square_size
    height = (board.rows+1) * square_size
    size = (width, height)
    screen = pygame.display.set_mode(size)

    def draw_board(board: ConnectX, px: Optional[tuple[int,int]] = None) -> None: 
        blue = (0,0,255)
        black = (0,0,0)
        red = (255,0,0)
        yellow = (255,255,0)
        board_flipped = np.flip(board.board,0)
        screen.fill(black)
        for col in range(board.cols):
            for row in range(board.rows):
                rect_pos = ((col)*square_size, (row+1)*square_size, square_size, square_size)
                circ_pos = ((col+0.5)*square_size, (row+1.5)*square_size)
                pygame.draw.rect(screen, blue, rect_pos)
                if board_flipped[row][col] == 1:
                    pygame.draw.circle(screen, red, circ_pos, square_size/2.5)
                elif board_flipped[row][col] == 2:
                    pygame.draw.circle(screen, yellow, circ_pos, square_size/2.5)
                else:
                    pygame.draw.circle(screen, black, circ_pos, square_size/2.5)
        
        if px is not None:
            px_x = min(max(px[0], 0.5*square_size), (board.cols-0.5)*square_size) 
            px_y = 0.5*square_size 
            if board.current_player == 2 or board.current_player == None:
                pygame.draw.circle(screen, yellow, (px_x,px_y), square_size/2.5)
            elif board.current_player == 1:
                pygame.draw.circle(screen, red, (px_x,px_y), square_size/2.5)
    
    def infer_click(px: tuple[int,int], board: ConnectX) -> int:
        col = int(px[0]/square_size)
        if col < 0:
            col = 0
        elif col > board.cols-1:
            col = board.cols - 1
        return col

    draw_board(board)
    pygame.display.update()
    
    while not(board.game_completed):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            
            if event.type == pygame.MOUSEMOTION:
                draw_board(board, event.pos)
                pygame.display.update()

            if event.type == pygame.MOUSEBUTTONDOWN:
                col = infer_click(event.pos, board)
                if board.is_valid_move(col):
                    board.move(col)
                    draw_board(board)
                    pygame.display.update()
                    if board.is_winning_move():
                        pygame.quit()
                        return print(f'Player {board.current_player} wins!')
                    board.switch_player()
    return None
        

if __name__ == '__main__':
    main()

        

