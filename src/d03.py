import utils


def parse(i):
    trees = set()
    x_len = 0
    y_len = 0
    for y, line in enumerate(i.splitlines()):
        for x, c in enumerate(line):
            if c == "#":
                trees.add((y, x))
            x_len = max(x_len, x + 1)
            y_len = max(y_len, y + 1)
    return trees, x_len, y_len


def silver(i, slope=[3, 1]):
    trees, x_len, y_len = parse(i)
    p = [0, 0]
    res = 0
    while p[0] <= y_len:
        if tuple(p) in trees:
            res += 1
        p[1] += slope[0]
        p[1] %= x_len
        p[0] += slope[1]
    return res


def gold(i):
    slopes = [[1, 1], [3, 1], [5, 1], [7, 1], [1, 2]]
    res = 1
    for x in slopes:
        res *= silver(i, x)
    return res


if __name__ == "__main__":
    e = utils.le(3)
    print(silver(e))
    i = utils.li(3)
    print(silver(i))
    e = utils.le(3)
    print(gold(e))
    i = utils.li(3)
    print(gold(i))
