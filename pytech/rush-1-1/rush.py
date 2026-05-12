import sys


def rush(x, y):
    """Print a rectangle using o, -, and |."""
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    tl, tr, bl, br = 'o', 'o', 'o', 'o'
    top = '-'
    side = '|'
    mid = ' '

    # 1xN or Nx1: corners overlap, use border if they don't match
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
