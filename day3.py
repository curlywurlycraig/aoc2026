def count_squares(lines):
    """
    Finding squares. It's a search problem.

    Pseudocode:
    For each char:
        if a ., skip

        record x and y

        for each char to the right, until the end of the line:
            if a ., skip

            record x2
            square_size is x2 - x

            check x2, y + square_size. if ., continue
            check x, y + square_size. if ., continue

            increment square counter

    return square counter
    """
    count = 0

    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == ".":
                continue

            for x2 in range(x+1, len(line)):
                c2 = lines[y][x2]
                if c2 == ".":
                    continue

                square_size = x2 - x
                y2 = y + square_size
                if y2 >= len(lines):
                    break

                if lines[y2][x2] == ".":
                    continue

                if lines[y2][x] == ".":
                    continue

                count += 1

    return count


def count_rotated_squares(lines):
    """OK.

    How _do_ we even rotate? I don't think we need to use trig here.

    I think there's some simpler hack.

    AH. Yes, we're just tracing a path around the square. So each subsequent
    point must be N manhattan distance away.

    And to avoid duplicates, we must trace clockwise only again.

    Pseudocode:
    For each char:
        if a ., skip

        record x and y

        for all chars right and down:
            if a ., skip

            record x2, y2
            xdiff is x2 - x
            ydiff is y2 - y

            x3 = x2 - ydiff
            y3 = y2 + xdiff
            if x3, y3 = ., continue

            x4 = x - ydiff
            y4 = y + xdiff
            if x4, y4 = ., continue

            increment square counter

    return square counter
    """
    count = 0
    found = {}

    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == ".":
                continue

            for x2 in range(x+1, len(line)):
                for y2 in range(y, len(lines)):
                    if x2 == x and y2 == y:
                        continue

                    c2 = lines[y2][x2]
                    if c2 == ".":
                        continue

                    xdiff = x2 - x
                    ydiff = y2 - y

                    x3 = x2 - ydiff
                    y3 = y2 + xdiff

                    if x3 >= len(line) or x3 < 0:
                        continue
                    if y3 >= len(lines) or y3 < 0:
                        continue
                    if lines[y3][x3] == ".":
                        continue

                    x4 = x - ydiff
                    y4 = y + xdiff
                    if x4 >= len(line) or x4 < 0:
                        continue
                    if y4 >= len(lines) or y4 < 0:
                        continue
                    if lines[y4][x4] == ".":
                        continue

                    count += 1

    return count

            

if __name__ == "__main__":
    f = open("inputs/day3.txt")
    i = f.read().splitlines()
    print(count_rotated_squares(i))