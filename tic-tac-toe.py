# Created the board (list of 9 empty spaces)
board = [" " for _ in range(9)]


# 🖨️ Function to print the board
def print_board():
    print("\n")
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---+---+---")
    print("\n")


# 🎯 Function to handle player move
def player_move(player):
    while True:
        try:
            move = int(input(f"Player {player}, choose position (0-8): ")) 
            
            if move < 0 or move > 8:
                print("❌ Invalid range! Choose 0–8.")
            elif board[move] != " ":
                print("❌ Spot already taken!")
            else:
                board[move] = player
                break

        except ValueError:
            print("❌ Please enter a number!")


# 🏆 Function to check winner
def check_winner(player):
    win_positions = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    
    for pos in win_positions:
        if all(board[i] == player for i in pos):
            return True
    return False


# 🎮 Main game loop
def play_game():
    current_player = "X"
    
    for turn in range(9):
        print_board()
        player_move(current_player)
        
        # Check if current player wins
        if check_winner(current_player):
            print_board()
            print(f"🎉 Player {current_player} wins!")
            return
        
        # 🔄 Switch player
        current_player = "O" if current_player == "X" else "X"
    
    # If no winner after 9 turns → draw
    print_board()
    print("🤝 It's a draw!")


# ▶️ Start the game
play_game()
