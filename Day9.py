#1. Build a simple pattern generator 
rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    print("*" * i)

#2. Create a matrix 2d list and print its transpose
# Create a 2D list (matrix)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Print original matrix
print("Original Matrix:")
for row in matrix:
    print(row)

# Transpose of the matrix
transpose = [[matrix[j][i] for j in range(len(matrix))] for i in range(len(matrix[0]))]

# Print transposed matrix
print("\nTranspose of Matrix:")
for row in transpose:
    print(row)
