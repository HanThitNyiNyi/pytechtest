import sys


def rush(x, y):
    """Print a rectangle with A and C swapped diagonally, B borders."""
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    tl, tr, bl, br = 'A', 'C', 'C', 'A'
    top = 'B'
    side = 'B'
    mid = ' '

    # single row/col — corners can disagree, default to border
    if (x == 1 or y == 1) and len({tl, tr, bl, br}) > 1:
        for _ in range(y):
            print(top * x)
        return

    for row in range(y):
        line = ''
        for col in range(x):
            if row == 0 and col == 0:
                line += tl
            elif row == 0 and col == x - 1:
                line += tr
            elif row == y - 1 and col == 0:
                line += bl
            elif row == y - 1 and col == x - 1:
                line += br
            elif row == 0 or row == y - 1:
                line += top
            elif col == 0 or col == x - 1:
                line += side
            else:
                line += mid
        print(line)


# rush(5, 3)
# rush(5, 1)
# rush(1, 1)
# rush(1, 5)
# rush(4, 4)
# rush(0, 5)
