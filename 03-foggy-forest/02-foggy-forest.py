def check_square(trees: list[str], i: int, j: int, size: int) -> int:
    squares: int = 0
    for rotation in range(size - 1):
        if (
            trees[i][j+rotation] == '#' and
            trees[i+rotation][j+size-1] == '#' and
            trees[i+size-1-rotation][j] == '#' and
            trees[i+size-1][j+size-1-rotation] == '#'
        ):
            squares += 1
    return squares

with open("input.txt") as file:
    trees: list[str] = [line.strip() for line in file.readlines()]

width: int = len(trees[0])
height: int = len(trees)

max_square: int = min(width, height)

square_count: int = 0

for square_size in range(2, max_square+1):
    for h in range(height - square_size + 1):
        for w in range(width - square_size + 1):
            square_count += check_square(trees, h, w, square_size)

print(square_count)
