# Experiment 8: 2D Array

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Row sum
for i in matrix:
    print("Row sum:", sum(i))

# Column sum
for j in range(3):
    col_sum = 0
    for i in range(3):
        col_sum += matrix[i][j]
    print("Column sum:", col_sum)

# Search
key = 5
found = False
for i in matrix:
    if key in i:
        found = True
print("Found:", found)