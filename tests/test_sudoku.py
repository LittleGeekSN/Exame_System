from app.games.sudoku.game import create_board, is_solved, solve_board


def test_sudoku_puzzle_has_a_complete_solution():
    board = create_board()

    assert solve_board(board) is True
    assert is_solved(board, board)
    assert all(1 <= value <= 9 for row in board for value in row)


def test_sudoku_solution_has_valid_rows_columns_and_boxes():
    board = create_board()
    solve_board(board)

    assert all(sorted(row) == list(range(1, 10)) for row in board)
    assert all(
        sorted(board[row][col] for row in range(9)) == list(range(1, 10))
        for col in range(9)
    )
