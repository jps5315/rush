import sys


def rush(x, y):
    """
    Display a square pattern based on x (width) and y (height).
    """
    if not isinstance(x, int) or not isinstance(y, int) or x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    for row in range(y):
        line = ""
        for col in range(x):
            if row == 0 and y > 1 and col == 0 and x > 1:
                line += "/"
            elif row == 0 and y > 1 and col == x - 1 and x > 1:
                line += "\\"
            elif row == y - 1 and row != 0 and col == 0 and x > 1:
                line += "\\"
            elif row == y - 1 and row != 0 and col == x - 1 and x > 1:
                line += "/"
            elif row == 0 or row == y - 1 or col == 0 or col == x - 1:
                line += "*"
            else:
                line += " "
        print(line)
