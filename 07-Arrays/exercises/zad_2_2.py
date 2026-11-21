if __name__ == "__main__":
    tic_tac_toe_board = [['X', 'O', 'X'], [' ', 'X', 'O'], ['O', ' ', 'X']]
    for row in tic_tac_toe_board:
        for cell in row:
            print(cell, end=" ")
        print()
