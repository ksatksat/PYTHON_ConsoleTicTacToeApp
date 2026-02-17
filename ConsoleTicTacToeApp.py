#!/usr/bin/env python3
"""
Console Tic-Tac-Toe Game

Features:
  - ASCII-drawn 3x3 board
  - Two-player mode (X and O)
  - Win and draw detection
  - Input by cell number (1-9)

Usage:
  ./tictactoe.py
"""
'''
board is a list of 9 strings, each ' ' (empty), 'X', or 'O'.

The nested helper cell(i):

If board[i] is not a space (' '), it returns whatever mark is there ('X' or 'O').

Otherwise it returns the cell’s index+1 as a string (so empty cells show 1–9).

The nine calls to cell(0) through cell(8) are arranged in three rows, 
with ASCII dividers (|, ---+---+---) to render the classic 3×3 grid.

Two blank print() calls add padding before and after the board.
'''
def draw_board(board):
    """Draws the current board state."""
    def cell(i):
        return board[i] if board[i] != ' ' else str(i+1)
    print()
    print(f" {cell(0)} | {cell(1)} | {cell(2)} ")
    print("---+---+---")
    print(f" {cell(3)} | {cell(4)} | {cell(5)} ")
    print("---+---+---")
    print(f" {cell(6)} | {cell(7)} | {cell(8)} ")
    print()

'''
wins is a list of the eight winning triples of indices:

Three rows, three columns, two diagonals.

For each (i,j,k) in wins, all(board[i] == mark for i in combo) 
checks whether all three positions contain the same mark ('X' or 'O').

any(...) returns True as soon as one winning line is found.
'''
def check_win(board, mark):
    """Returns True if the given mark has won."""
    wins = [
        (0,1,2),(3,4,5),(6,7,8),  # rows
        (0,3,6),(1,4,7),(2,5,8),  # cols
        (0,4,8),(2,4,6)           # diags
    ]
    '''
    Data Structures Involved
    board is a list of 9 elements, each either 'X', 'O', or ' ' (empty).

    mark is the symbol we’re testing for win—either 'X' or 'O'.

    wins is a list of 8 tuples, each tuple containing three 
    indices into the board list. 
    2. The all(...) Part
    This is a generator expression:
    It produces a sequence of Boolean results, one for each i in the current combo tuple.

    all(...) takes that sequence and returns:

    True if every element of the sequence is True.

    False as soon as it encounters a False (no need to check the rest).

    In our Tic‑Tac‑Toe context, for a given combo (say (0,1,2)), all(...) checks:
    If all three spots contain the same mark, that line is a winning line.
    3. The Outer any(...) Part
    This is another generator expression, this time iterating over every combo in wins:
    It yields one Boolean per combo: whether that particular line is all-mark or not.

    any(...) then returns:

    True if at least one item from that sequence is True.

    False only if all items are False.

    In other words, it checks “Is there any winning line in which all three cells match mark?”

    4. Putting It Together
    For each combo in the list of possible winning lines:
    
    Check all three positions for equality with mark.
    
    Yield True if they all match, False otherwise.
    
    any(...) scans these yielded values:
    
    If it finds one True (i.e., one winning line), it immediately returns True—we’ve detected a win.
    
    If it checks all eight lines and none are fully mark, it returns False—no win.
    
    Thus this single line succinctly—but clearly—answers the question 
    “Has this player (mark) completed any of the eight win patterns?” and returns the result.
    '''
    return any(all(board[i] == mark for i in combo) for combo in wins)
'''
A draw happens when every cell is filled (cell != ' '), and since 
we check for win before draw in the main loop, we know 
there is no winner when this returns True.
'''

def check_draw(board):
    """Returns True if the board is full with no winner."""
    return all(cell != ' ' for cell in board)
'''
Loop until valid:

Prompt “Player X (or O), choose a cell (1–9)”.

Convert the user’s input to an integer index (0–8).

If the number is out of range, or that board spot isn’t empty, 
it prints an error and loops again.

On success, returns the chosen index to place the mark.
'''

def get_move(board, player):
    """Prompts the player to choose a cell 1-9."""
    while True:
        try:
            choice = input(f"Player {player}, choose a cell (1-9): ").strip()
            idx = int(choice) - 1
            if idx < 0 or idx > 8:
                print("Invalid cell number. Choose 1-9.")
                continue
            if board[idx] != ' ':
                print("Cell already taken. Choose another.")
                continue
            return idx
        except ValueError:
            print("Please enter a number between 1 and 9.")

'''
Initialize an empty board and set current_player = 'X'.

Display the empty board.

Loop:

Call get_move() to read where the current player wants to go.

Update board and redraw it.

Check for a win—if so, announce and break out of the loop.

Check for a draw—if so, break.

Otherwise toggle the player (X → O or O → X) and repeat.

When the loop ends, print a final “Game over” message.
'''
def main():
    board = [' '] * 9
    current_player = 'X'

    print("Welcome to Tic-Tac-Toe!")
    draw_board(board)

    while True:
        move = get_move(board, current_player)
        board[move] = current_player
        draw_board(board)

        if check_win(board, current_player):
            print(f"Player {current_player} wins! Congratulations!")
            break
        if check_draw(board):
            print("It's a draw!")
            break

        # Switch player
        current_player = 'O' if current_player == 'X' else 'X'

    print("Game over. Thanks for playing!")

if __name__ == '__main__':
    main()
