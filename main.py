import random
from colorama import init, Fore, Style

init(autoreset=True)

def show_grid(cells):
    print()

    def style_cell(value):
        if value == 'X':
            return Fore.RED + value + Style.RESET_ALL
        elif value == 'O':
            return Fore.BLUE + value + Style.RESET_ALL
        else:
            return Fore.YELLOW + value + Style.RESET_ALL

    print(' ' + style_cell(cells[0]) + ' | ' + style_cell(cells[1]) + ' | ' + style_cell(cells[2]))
    print(Fore.CYAN + '---+---+---' + Style.RESET_ALL)
    print(' ' + style_cell(cells[3]) + ' | ' + style_cell(cells[4]) + ' | ' + style_cell(cells[5]))
    print(Fore.CYAN + '---+---+---' + Style.RESET_ALL)
    print(' ' + style_cell(cells[6]) + ' | ' + style_cell(cells[7]) + ' | ' + style_cell(cells[8]))
    print()

def choose_symbol():
    mark = ''

    while mark not in ['X', 'O']:
        mark = input(
            Fore.GREEN + "Choose your symbol (X/O): " + Style.RESET_ALL
        ).upper()

    if mark == 'X':
        return 'X', 'O'
    else:
        return 'O', 'X'

def make_move(cells, mark):
    position = -1

    while position not in range(1, 10) or not cells[position - 1].isdigit():
        try:
            position = int(input("Select a position from 1 to 9: "))

            if position not in range(1, 10) or not cells[position - 1].isdigit():
                print("That position is unavailable. Try another one.")
        except ValueError:
            print("Enter a valid number from 1 to 9.")

    cells[position - 1] = mark

def computer_turn(cells, computer_mark, user_mark):
    for index in range(9):
        if cells[index].isdigit():
            test_board = cells.copy()
            test_board[index] = computer_mark

            if winner(test_board, computer_mark):
                cells[index] = computer_mark
                return

    for index in range(9):
        if cells[index].isdigit():
            test_board = cells.copy()
            test_board[index] = user_mark

            if winner(test_board, user_mark):
                cells[index] = computer_mark
                return

    available = [index for index in range(9) if cells[index].isdigit()]
    selected = random.choice(available)
    cells[selected] = computer_mark

def winner(cells, mark):
    winning_patterns = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for pattern in winning_patterns:
        if cells[pattern[0]] == cells[pattern[1]] == cells[pattern[2]] == mark:
            return True

    return False

def board_filled(cells):
    return all(not item.isdigit() for item in cells)

def start_game():
    print("Welcome to the Ultimate Tic-Tac-Toe Challenge!")
    username = input(
        Fore.GREEN + "What's your name? " + Style.RESET_ALL
    )

    while True:
        cells = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
        user_mark, computer_mark = choose_symbol()
        current_turn = 'User'
        playing = True

        while playing:
            show_grid(cells)

            if current_turn == 'User':
                make_move(cells, user_mark)

                if winner(cells, user_mark):
                    show_grid(cells)
                    print(f"Well done, {username}! You won! 🎉")
                    playing = False

                elif board_filled(cells):
                    show_grid(cells)
                    print("The match ended in a draw!")
                    break

                else:
                    current_turn = 'Computer'

            else:
                computer_turn(cells, computer_mark, user_mark)

                if winner(cells, computer_mark):
                    show_grid(cells)
                    print("The computer got three in a row! 🤖")
                    playing = False

                elif board_filled(cells):
                    show_grid(cells)
                    print("The match ended in a draw!")
                    break

                else:
                    current_turn = 'User'

        again = input("Would you like another round? (yes/no): ").lower()

        if again != 'yes':
            print("Thanks for playing! See you next time! 👋")
            break

if __name__ == "__main__":
    start_game()