import time

# Function to print the board
def print_board(board, n):
    # O(n²) to print all cells
    for i in range(n):              # O(n)
        for j in range(n):          # O(n)
            print("Q " if board[i][j] == 1 else ". ", end="")
        print()
    print()
    # Total: O(n²)


# Function to check if a queen can be placed at board[row][col]
def is_safe(board, row, col, n):
    # Check column → O(n)
    for i in range(row):  # at most n checks
        if board[i][col] == 1:
            return False

    # Check upper-left diagonal → O(n)
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper-right diagonal → O(n)
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    # Total checks = O(n)
    return True


# Recursive function to solve N-Queens
def solve_n_queens(board, row, n):
    # Base condition → O(1)
    if row == n:  # all queens placed
        print_board(board, n)  # O(n²)
        return

    # Try placing queen in each column → O(n)
    for col in range(n):  # Loop executes n times
        if is_safe(board, row, col, n):  # O(n)
            board[row][col] = 1          # Place queen → O(1)
            solve_n_queens(board, row + 1, n)  # Recursive call → exponential
            board[row][col] = 0          # Backtrack → O(1)

    """
    Each recursive level (row) tries n columns.
    For every valid position, a recursive call explores further rows.
    Hence, total calls are approximately O(N!) in worst case.
    """


def main():
    n = int(input("Enter number of queens: "))

    board = [[0 for _ in range(n)] for _ in range(n)]  # O(n²) space

    start_time = time.time_ns()
    print(f"\nAll possible solutions for {n}-Queens:\n")
    solve_n_queens(board, 0, n)
    end_time = time.time_ns()

    print(f"Execution Time: {(end_time - start_time) / 1e6:.3f} ms")


if __name__ == "__main__":
    main()


"""
-------------------------------------------------------------
STEP-BY-STEP TIME COMPLEXITY ANALYSIS
-------------------------------------------------------------
1️⃣ print_board() → O(n²)
   - Two nested loops print each cell.

2️⃣ is_safe() → O(n)
   - Checks column, and two diagonals (each ≤ n).

3️⃣ solve_n_queens():
   - For each row (n levels deep):
       → Tries n columns → O(n)
       → Calls is_safe() for each → O(n)
       → Places and removes queen → O(1)
       → Recurses into next row
   - Total branching → O(n!) in worst case
     (Each queen placed in a valid column → factorial combinations)

4️⃣ main():
   - Input reading → O(1)
   - Board initialization → O(n²)
   - Single recursive call → O(n!)

-------------------------------------------------------------
OVERALL TIME COMPLEXITY:
   T(n) = O(n!) × O(n) ≈ O(n!)
   (is_safe() runs O(n) times for each of O(n!) recursive calls)

SPACE COMPLEXITY:
   - Board: O(n²)
   - Recursion stack: O(n)
   ⇒ Total Space = O(n²)
-------------------------------------------------------------
EXAMPLE (n = 4):
   Possible recursive states ~ 4! = 24
   Each safety check ~ O(4)
   Overall operations ≈ 24 × 4 = O(96)

-------------------------------------------------------------
SUMMARY:
-------------------------------------------------------------
Function             | Time Complexity | Space Complexity
-------------------------------------------------------------
is_safe()            | O(n)            | O(1)
print_board()        | O(n²)           | O(1)
solve_n_queens()     | O(n!)           | O(n)
main()               | O(n!)           | O(n²)
-------------------------------------------------------------
Overall              | O(n!)           | O(n²)
-------------------------------------------------------------
"""
