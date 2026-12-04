# =====================================================================
# CODING FOR DATA SCIENCE AND ANALYTICS
# Exercise Session 7: Functional Syntax and NumPy Arrays - Solutions
# =====================================================================

import math
import random
import numpy as np
from numpy.linalg import norm

# ---------------------------------------------------------------------
# EXERCISE 1: Z-Scores and Outlier Filtering (map + zip)
# ---------------------------------------------------------------------
print("--- EXERCISE 1: Z-SCORES AND OUTLIER FILTERING ---\n")

nums = [10, 12, 15, 11, 14, 10, 10, 10, 15, 10, 10, 10, 3000]

# Compute sample mean (mu) and sample standard deviation (sigma)
mu = sum(nums) / len(nums)
sigma = math.sqrt(sum((x - mu) ** 2 for x in nums) / (len(nums) - 1))

# 1. Compute z-scores using map() and a lambda function
z = list(map(lambda x: (x - mu) / sigma, nums))

# 2. Identify outliers (|z| > 3) by zipping nums and z together
outliers = [x for x, z_val in zip(nums, z) if abs(z_val) > 3]

print(f"Dataset:  {nums}")
print(f"Mean:     {mu:.2f}")
print(f"Std Dev:  {sigma:.2f}")
print(f"Z-scores: {[round(val, 2) for val in z]}")
print(f"Outliers (|z| > 3): {outliers}")
print("\n" + "=" * 60 + "\n")


# ---------------------------------------------------------------------
# EXERCISE 2: NumPy Fancy Indexing, Slicing & Axis Means
# ---------------------------------------------------------------------
print("--- EXERCISE 2: NUMPY FANCY INDEXING, SLICING & AXES ---\n")

# --- PART A: Fancy Indexing (Slide 18) ---
# Create a 5x5 array where arr[i, j] = i * 5 + j
arr = np.arange(25).reshape(5, 5)
print("5x5 Array:\n", arr)

# Extract main diagonal elements using fancy indexing
diag_indices = [0, 1, 2, 3, 4]
diagonal = arr[diag_indices, diag_indices]
print("\nMain diagonal (fancy indexing):", diagonal)

# Extract elements at positions (0, 4), (2, 3), and (4, 0)
row_idx = [0, 2, 4]
col_idx = [4, 3, 0]
selected_elements = arr[row_idx, col_idx]
print("Elements at (0,4), (2,3), (4,0):", selected_elements)

# --- PART B: Slicing & Axis Means (Slide 28) ---
grades2 = np.array([[94, 77, 90], [100, 81, 82]])
print("\nOriginal grades2 array:\n", grades2)

# Create a new 2x2 array with the last two elements of each row
# Using .copy() ensures the new array does not share memory with grades2
sub_grades = grades2[:, -2:].copy()
print("\nNew 2x2 array (last two elements of each row):\n", sub_grades)

# Compute mean by columns (axis=0) and by rows (axis=1)
col_means = sub_grades.mean(axis=0)
row_means = sub_grades.mean(axis=1)
print(f"Mean by columns (axis=0): {col_means}")
print(f"Mean by rows    (axis=1): {row_means}")
print("\n" + "=" * 60 + "\n")


# ---------------------------------------------------------------------
# EXERCISE 3: NumPy Linear Algebra - Customer Similarity
# ---------------------------------------------------------------------
print("--- EXERCISE 3: NUMPY LINEAR ALGEBRA (CUSTOMER SIMILARITY) ---\n")

cust_a = np.array([10, 9, 3, 2])
cust_b = np.array([2, 5, 12, 1])

# 1. Calculate L1, L2, and L_inf norms of cust_a
norm_l1 = norm(cust_a, 1)
norm_l2 = norm(cust_a, 2)
norm_inf = norm(cust_a, np.inf)

print(f"Customer A vector: {cust_a}")
print(f"L1 norm:    {norm_l1:.2f}")
print(f"L2 norm:    {norm_l2:.2f}")
print(f"L_inf norm: {norm_inf:.2f} (Matches max value? {norm_inf == cust_a.max()})")

# 2. Compute the dot product between cust_a and cust_b
dot_product = np.dot(cust_a, cust_b)
print(f"\nDot product (cust_a . cust_b): {dot_product}")

# 3. Compute cosine similarity: cos(theta) = (a . b) / (||a||_2 * ||b||_2)
# Values close to 1 mean very similar profiles; close to 0 mean orthogonal/unrelated.
cos_theta = dot_product / (norm(cust_a, 2) * norm(cust_b, 2))
print(f"Cosine similarity: {cos_theta:.4f}")
print("\n" + "=" * 60 + "\n")


# ---------------------------------------------------------------------
# EXERCISE 4: Tic-Tac-Toe (Tris) with NumPy (2-Player & Optional vs PC)
# ---------------------------------------------------------------------

import numpy as np


def check_winner(board, player):
    """Check whether the current player has won."""

    # Check rows and columns
    for i in range(3):
        # Check the i-th row.
        if (board[i, :] == player).all():
            return True
        # Check the i-th column.
        if (board[:, i] == player).all():
            return True

    # Check the main diagonal using fancy indexing.
    if (board[[0, 1, 2], [0, 1, 2]] == player).all():
        return True

    # Check the secondary diagonal using fancy indexing.
    if (board[[0, 1, 2], [2, 1, 0]] == player).all():
        return True

    # No winning combination was found.
    return False


# Initialize a 3x3 NumPy array with empty cells.
board = np.full((3, 3), "-")

# Player X starts the game.
current_player = "X"

# Sentinel variable controlling the main loop.
game_over = False

print("Welcome to Tic-Tac-Toe!")
print(board)


while not game_over:

    print("\nCurrent player:", current_player)

    # Ask the current player to choose a cell.
    row = int(input("Enter row (0, 1, 2): "))
    col = int(input("Enter column (0, 1, 2): "))

    # Check whether the indices are valid.
    if row < 0 or row > 2 or col < 0 or col > 2:
        print("Invalid position. Try again.")

    # Check whether the selected cell is already occupied.
    elif board[row, col] != "-":
        print("Cell already occupied. Try again.")

    else:
        # Place the current player's symbol on the board.
        board[row, col] = current_player
        print(board)

        # Check whether the current player has won.
        if check_winner(board, current_player):
            print("Player", current_player, "wins!")
            game_over = True

        # If there are no empty cells, the game is a tie.
        elif (board != "-").all():
            print("It's a tie!")
            game_over = True

        else:
            # Switch to the other player.
            if current_player == "X":
                current_player = "O"
            else:
                current_player = "X"


### ------------------------- ###
### Human vs Computer version ###
### ------------------------- ###

def check_winner(board, player):
    """Check whether the current player has won."""

    for i in range(3):
        # Check the i-th row.
        if (board[i, :] == player).all():
            return True
        # Check the i-th column.
        if (board[:, i] == player).all():
            return True

    # Check the main diagonal.
    if (board[[0, 1, 2], [0, 1, 2]] == player).all():
        return True

    # Check the secondary diagonal.
    if (board[[0, 1, 2], [2, 1, 0]] == player).all():
        return True

    return False


def computer_move(board):
    """Return a randomly selected empty position."""

    # Create an empty list of available positions.
    available_cells = []

    # Iterate through every cell of the board.
    for row in range(3):
        for col in range(3):

            # Store the coordinates if the cell is empty.
            if board[row, col] == "-":
                available_cells.append((row, col))

    # Randomly select one of the available positions.
    return random.choice(available_cells)


# Initialize a 3x3 NumPy array with empty cells.
board = np.full((3, 3), "-")

# The human player starts the game.
current_player = "X"

# Sentinel variable controlling the main loop.
game_over = False

print("Welcome to Tic-Tac-Toe!")
print("You are X. The computer is O.")
print(board)


while not game_over:

    # Human player's turn.
    if current_player == "X":
        print("\nYour turn!")
        row = int(input("Enter row (0, 1, 2): "))
        col = int(input("Enter column (0, 1, 2): "))

    # Computer's turn.
    else:
        print("\nComputer's turn!")
        # Obtain a random valid position.
        row, col = computer_move(board)
        print("Computer selected:", row, col)


    # Check whether the indices are valid.
    if row < 0 or row > 2 or col < 0 or col > 2:
        print("Invalid position. Try again.")

    # Check whether the selected cell is empty.
    elif board[row, col] != "-":
        print("Cell already occupied. Try again.")

    else:
        # Place the current player's symbol.
        board[row, col] = current_player
        print(board)

        # Check whether the current player has won.
        if check_winner(board, current_player):
            if current_player == "X":
                print("You win!")
            else:
                print("The computer wins!")
            game_over = True

        # Check whether the board is full.
        elif (board != "-").all():
            print("It's a tie!")
            game_over = True

        else:
            # Switch to the other player.
            if current_player == "X":
                current_player = "O"
            else:
                current_player = "X"
