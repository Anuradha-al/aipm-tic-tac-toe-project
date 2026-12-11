# In this script you can write your code.
# Start by writing all the functions.
# In the last part after if __name__ == "__main__": you can call the functions to play your game.
# If you run `uv run python tic_tac_toe.py` in the command line the game will start. Try it out! ;)

RED = "\033[91m"
BLUE = "\033[94m"
GRAY = "\033[90m"
BOLD = "\033[1m"
RESET = "\033[0m"

# Function for create board. Create an empty 3x3 board.
def create_board():
    grid = []
    for i in range(3):
        grid.append([" "] * 3)

    return grid

# displays the rows and columns 3x3
def display_board(board):
    print()
    print(f"{GRAY}     1   2   3{RESET}")
    for row_number, row in enumerate(board, start=1):
        cells = " │ ".join(color_cell(cell) for cell in row)
        print(f"  {GRAY}{row_number}{RESET}  {cells}")
        if row_number < 3:
            print("   ----+---+---")
    print()

# sets cell text color : X - red, O - blue, empty cell - gray
def color_cell(cell):
    if cell == "X":
        return f"{BOLD}{RED}X{RESET}"
    if cell == "O":
        return f"{BOLD}{BLUE}O{RESET}"
    return f"{GRAY}·{RESET}"

# Ask player 1 to select one sysmbol from X and O. Player 1 starts the game. 
def choose_symbol():
    while True:
        choice = input("Player 1, do you want to be X or O? ").strip().upper()
        if choice in ("X", "O"):
            other = "O" if choice == "X" else "X"
            print(f"Player 1 is {choice}, Player 2 is {other}. {choice} Starts the Game!")
            return choice
        print("Please type X or O.")

# Ask player to select a row and comun numbers like '2,3' or '2 3'
# validates the input value and splits into row and column
def get_move(board, player):

    while True:
        input_val = input(f"Player {player}, Please select row and column (e.g. 2 3 or 2,3): ")
        input_row_col = input_val.replace(",", " ").split()

        if len(input_row_col) != 2 or not all(p.isdigit() for p in input_row_col):
            print("Please enter two numbers between 1 and 3, like: 2 3 or 2,3")
            continue

        row, col = int(input_row_col[0]) - 1, int(input_row_col[1]) - 1

        if not (0 <= row < 3 and 0 <= col < 3):
            print("Row and column must be between 1 and 3.")
            continue

        if board[row][col] != " ":
            print("That cell is already taken. Choose another one.")
            continue

        return row, col

# check all 8 winning combinations, return true if player has 3 rows / columns / diagonals 
def check_winner(board, player):

    # Rows and columns
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True

    # Diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False

# retrun True when all cells are filled, but no winning combination
def check_draw(board):
    return all(cell != " " for row in board for cell in row)

# This is main function for the Game.x
# This function creates, displays game board and player 1 selects the desired symbol
# Switches the player after they selecting desired the row and column
# after each step it check for winning combinations
# if winning combination is not satisfied, checks for draw.
def play_game():
    board = create_board()
    current_player = choose_symbol() #"X" # default

    while True:
        display_board(board)
        row, col = get_move(board, current_player)
        board[row][col] = current_player

        if check_winner(board, current_player):
            display_board(board)
            print(f"Player {current_player} wins! Congratulations!")
            break

        if check_draw(board):
            display_board(board)
            print("It's a draw!")
            break

        
        current_player = "O" if current_player == "X" else "X"




# Tic-tac-toe game
if __name__ == "__main__":
    # Start a new round of Tic-tac-toe
    print("Welcome to a new round of Tic-Tac-Toe!")

    while True:
        play_game()
        again = input("Do you want to play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


