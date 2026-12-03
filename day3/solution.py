with open("input", "r") as f:
    tree_map = [list(ln) for ln in f.read().splitlines()]

def is_out_of_bounds(corner):
    return corner[0] < 0 or corner[1] < 0 or corner[0] >= len(tree_map) or corner[1] >= len(tree_map[corner[0]])

def get_rotated_coords(y, x, distance):
    possible_squares = []
    for step in range(distance):
        top_right_corner = (y + step, x + distance - step)
        bottom_left_corner = (y + distance - step, x - step)
        bottom_right_corner = (y + distance, x + distance - 2*step)
        possible_square = [top_right_corner, bottom_left_corner, bottom_right_corner]
        if any(is_out_of_bounds(corner) for corner in possible_square):
            continue
        possible_squares.append(possible_square)
    return possible_squares

squares = 0
p2_squares = 0
for y in range(len(tree_map)):
    for x in range(len(tree_map[y])):
        if tree_map[y][x] == "#":
            for i in range(1, len(tree_map)):
                sq_corners = [(y+i, x+i), (y, x+i), (y+i, x)]
                if not any(is_out_of_bounds(c) for c in sq_corners) and all(tree_map[c[0]][c[1]] == "#" for c in sq_corners):
                    squares += 1
                rotated_squares = get_rotated_coords(y, x, i)
                for square in rotated_squares:
                    if all(tree_map[corner[0]][corner[1]] == "#" for corner in square):
                        p2_squares += 1

print("Part 1:", squares)
print("Part 2:", p2_squares)
