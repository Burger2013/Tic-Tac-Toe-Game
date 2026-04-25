#Tic tac toe game in python! 

import random
import time


def print_board(board):
    #We need this method for the end of every turn.
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board, player):
    # Check each row
    for row in board:
        if all(cell == player for cell in row):
            return True
    # Check each column
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def is_draw(board):
    return all(cell != " " for row in board for cell in row)

def display_winner(winner):
    if winner == "X":
        print("Congratulations! You win player X!")
    elif winner == "O":
        print("Good job, player O, You win!")
    else:
        print("It's a draw!")

def main_menu():
    print("Welcome to Tic Tac Toe!", "\n", "Please select an option:", "\n", "1. Start Game Now", "\n", "2. View in-game store", "\n", "3. Hear a Funny Joke", "\n")
    response = input("")
    while response not in ["1", "2", "3"]:
        print("Invalid option. Please select 1, 2, or 3.")
        response = input("")
    if response == "2":
        view_store()
    elif response == "3":
        hear_joke()

def hear_joke():
    print("\n")
    jokes = ["Why does the programmer stomp their feet when they get mad? Because they need to squash all the bugs!", "What's the meaning of life? Playing Tic-tac-toe, Silly!", "Why can't a doubly linked list get lost? Because it always knows where it came from!"]
    print(random.choice(jokes))
    print("\n")
    time.sleep(2.5)
    main_menu()

def view_store():
    print("\n", "Welcome to the in-game store! Here you can purchase tic-tac-tokens, which can be used to do nothing!")
    print("1: 1 tic-tac-token: 0.10 USD\n2: 10 tic-tac-tokens: 0.70 USD\n3: 100 tic-tac-tokens: 6.00 USD\n4: 1000 tic-tac-tokens: 50.00 USD (Best offer!)")
    response = input("Please select an option to purchase tic-tac-tokens, or press 0 to return to the main menu: ")
    while response not in ["0", "1", "2", "3", "4"]:
        print("Invalid option. Please select 0, 1, 2, 3, or 4.")
        response = input("Please select an option to purchase tic-tac-tokens: ")
    if response in ["1", "2", "3", "4"]:
        print("Processing your purchase...")
        time.sleep(2)  # Simulate processing time
        print("Purchase successful! Your tic-tac-tokens have been added to your account.(Not yet implemented.)")
        main_menu()
    if response == "0":
        main_menu()
    
def play_ad():
    ad1 = "Buy a new product! Go to a website and buy it!"
    ad2 = "Quick! Check out our new game! It's the best game ever! You won't regret it!        (it's not out yet)"
    ad3 = "Don't you hate it when you drop your drink and make a mess? well guess what I do too, it makes me sad."
    ad4 = "Phew! All this tic tac toe is making me thirsty! I could really go for a nice refreshing beverage right now! Maybe a soda? Perhaps juice? Or maybe even water? I'm not sure yet, but I do know that I want one right now!"
    ad5 = "Connection lost. Reconnecting............... Connection reestablished."
    ad6 = "Buy some Tic-tac-tokens! You've got to trust me, just buy some! You never know when you might need them!"
    ad = random.choice([ad1, ad2, ad3, ad4, ad5, ad6])
    for char in ad:
        # Ads wil be printed one character at a time to ensure the users take their time to appreciate it.
        print(char, end="", flush=True)
        wait_time = random.uniform(0.01, 0.05)  # Random delay between characters
        time.sleep(wait_time) 
    print("\n")


def tic_tac_toe():
    # Begin each game with a home menu, where the player has different menu options.
    main_menu()
    board = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
    current_player = random.choice(["X", "O"])
    print(f"Game Start! {current_player if current_player == 'X' else 'O'} goes first.")
    while True:
        print_board(board) # Prints result from last turn.
        if current_player == "X":
            # for the ease of the player, we will have rows and columns listed as 1, 2, and 3.
            row = int(input(f"Player {current_player}, enter row (1-3): ")) - 1
            col = int(input(f"Player {current_player}, enter column (1-3): ")) - 1
        else:
            # second player takes their turn.
            row = int(input(f"Player {current_player}, enter row (1-3): ")) - 1
            col = int(input(f"Player {current_player}, enter column (1-3): ")) - 1
        try:
            if board[row][col] == " ":
                board[row][col] = current_player
                if check_winner(board, current_player):
                    print_board(board)
                    display_winner(current_player)
                    tic_tac_toe()  # Start a new game after a win or draw.
                elif is_draw(board):
                    print_board(board)
                    print("The game is a draw!")
                    tic_tac_toe()  # Start a new game after a win or draw.
                current_player = "O" if current_player == "X" else "X"
            else:
                print("Someone's not looking at the board!")
        except (ValueError, IndexError):
            print("That is NOT between 1 and 3.")
        # Now, as with all modern video games, we need to implement forced advertisements.
        if random.random() < 0.5:
            play_ad()


if __name__ == "__main__":
    tic_tac_toe()