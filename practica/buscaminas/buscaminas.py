MINE = 9

BOARD = [
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1]
]


def find_mines(board, new_board):
    rows = len(board)
    columns = len(board[0])
    for i in range(rows):
        for j in range(columns):
            if board[i][j] == 1:  # Si encontramos una mina
                new_board[i][j] = MINE  # Marcamos con 9
                update_neighbors(new_board, i, j)

    return new_board


def update_neighbors(board, mine_row, mine_column):
    rows = len(board)
    columns = len(board[0])

    for i in range(mine_row - 1, mine_column + 2):
        for j in range(mine_row - 1, mine_column + 2):
            # Verificar que estamos dentro del tablero
            if 0 <= i < rows and 0 <= j < columns:
                # Verificar que no sea una mina
                if board[i][j] != MINE:
                    board[i][j] += 1  # Incrementar contador
                    print(f"  Vecino [{i}][{j}] incrementado a {board[i][j]}")


def create_board(board):
    rows = len(board)
    columns = len(board[0])

    new_board = []

    for i in range(rows):
        row = []
        for j in range(columns):
            row.append(0)
        new_board.append(row)

    return new_board


def main():
    aux_board = create_board(BOARD)
    new_board = find_mines(BOARD, aux_board)
    print(BOARD)
    print(new_board)


if __name__ == "__main__":
    main()
