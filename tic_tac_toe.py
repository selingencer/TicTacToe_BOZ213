from random import randrange

# --- Tahta oluşturma ---
def create_board():
    return [[1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]]

# --- Tahtayı yazdırma ---
def print_board(board):
    for row in board:
        print("+---+---+---+")
        print("|", row[0], "|", row[1], "|", row[2], "|")
    print("+---+---+---+")

# --- Kullanıcıdan hamle alma ---
def get_user_move(board):
    while True:
        try:
            move = int(input("Hamleni yap (1-9): "))
            if move < 1 or move > 9:
                print("Lütfen 1-9 arası bir sayı gir.")
                continue
            row = (move - 1) // 3
            col = (move - 1) % 3
            if board[row][col] in ['X', 'O']:
                print("Bu kare dolu, başka birini seç!")
                continue
            return row, col
        except ValueError:
            print("Lütfen geçerli bir sayı gir.")

# --- Bilgisayarın rastgele hamlesi ---
def get_computer_move(board):
    empty_cells = []
    for r in range(3):
        for c in range(3):
            if board[r][c] not in ['X', 'O']:
                empty_cells.append((r, c))
    if empty_cells:
        return empty_cells[randrange(len(empty_cells))]
    return None

# --- Kazanan kontrolü ---
def check_winner(board, symbol):
    for i in range(3):
        # Satır veya sütun kontrolü
        if all(board[i][j] == symbol for j in range(3)) or all(board[j][i] == symbol for j in range(3)):
            return True
    # Çapraz kontrolü
    if board[0][0] == board[1][1] == board[2][2] == symbol:
        return True
    if board[0][2] == board[1][1] == board[2][0] == symbol:
        return True
    return False

# --- Beraberlik kontrolü ---
def is_draw(board):
    return all(str(cell).isalpha() for row in board for cell in row)

# --- Ana oyun döngüsü ---
def main():
    board = create_board()
    computer_symbol = 'X'
    user_symbol = 'O'
    
    # Bilgisayar ilk hamlesini ortaya koyar
    board[1][1] = computer_symbol
    print("Bilgisayar başladı!")
    
    while True:
        print_board(board)
        # Kullanıcı hamlesi
        row, col = get_user_move(board)
        board[row][col] = user_symbol

        if check_winner(board, user_symbol):
            print_board(board)
            print("🎉 Kazandın! Tebrikler!")
            break

        if is_draw(board):
            print_board(board)
            print("🤝 Berabere!")
            break

        # Bilgisayar hamlesi
        move = get_computer_move(board)
        if move:
            r, c = move
            board[r][c] = computer_symbol
            print(f"Bilgisayar hamlesi yaptı ({r*3 + c + 1})")
        else:
            print("Hamle kalmadı!")
            break

        if check_winner(board, computer_symbol):
            print_board(board)
            print("💻 Bilgisayar kazandı!")
            break

        if is_draw(board):
            print_board(board)
            print("🤝 Berabere!")
            break

if __name__ == "__main__":
    main()
