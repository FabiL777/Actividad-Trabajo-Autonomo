import random

# -----------------------------
# 1. Generate 10x10 matrix
# -----------------------------
rows, cols = 10, 10
matrix = [[random.randint(1, 100) for _ in range(cols)] for _ in range(rows)]

print("Generated Matrix:")
for row in matrix:
    print(row)

# -----------------------------
# 2. Find max, min, and positions
# -----------------------------
max_val = matrix[0][0]
min_val = matrix[0][0]
max_pos = (0, 0)
min_pos = (0, 0)

for i in range(rows):
    for j in range(cols):
        if matrix[i][j] > max_val:
            max_val = matrix[i][j]
            max_pos = (i, j)
        if matrix[i][j] < min_val:
            min_val = matrix[i][j]
            min_pos = (i, j)

print("\nMaximum altitude:", max_val, "at position", max_pos)
print("Minimum altitude:", min_val, "at position", min_pos)

# -----------------------------
# 3. Average altitude
# -----------------------------
total = sum(sum(row) for row in matrix)
average = total / (rows * cols)

print("Average altitude:", average)

# -----------------------------
# 4. Minimum effort path (DP)
# -----------------------------
# effort[i][j] = minimum effort to reach (i,j)
effort = [[0] * cols for _ in range(rows)]
path = [[None] * cols for _ in range(rows)]

# Fill DP table
for i in range(rows):
    for j in range(cols):
        if i == 0 and j == 0:
            effort[i][j] = 0
        else:
            options = []
            
            if i > 0:
                up_cost = effort[i-1][j] + abs(matrix[i][j] - matrix[i-1][j])
                options.append((up_cost, (i-1, j)))
            
            if j > 0:
                left_cost = effort[i][j-1] + abs(matrix[i][j] - matrix[i][j-1])
                options.append((left_cost, (i, j-1)))
            
            effort[i][j], path[i][j] = min(options)

# -----------------------------
# 5. Reconstruct path
# -----------------------------
i, j = rows - 1, cols - 1
optimal_path = []

while (i, j) != (0, 0):
    optimal_path.append((i, j))
    i, j = path[i][j]

optimal_path.append((0, 0))
optimal_path.reverse()

print("\nMinimum effort path:")
print(optimal_path)

print("Total effort:", effort[rows - 1][cols - 1])