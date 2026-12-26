import random
from logic import is_valid_sudoku
valid = [
    list("534678912"), list("672195348"),
    list("198342567"), list("859761423"),
    list("426853791"), list("713924856"),
    list("961537284"), list("287419635"),
    list("345286179")
]
assert is_valid_sudoku(valid) == True
invalid = [r.copy() for r in valid]
invalid[0][0] = '6'
assert is_valid_sudoku(invalid) == False
for _ in range(1000):
    board = [list(".........") for _ in range(9)]
    assert is_valid_sudoku(board) == True
print("All test cases passed!")