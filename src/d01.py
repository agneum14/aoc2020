import utils


def parse(i):
    return [int(x) for x in i.splitlines()]


def silver(i):
    xs = parse(i)
    res = -1
    for i in range(len(xs) - 1):
        for j in range(i + 1, len(xs)):
            if xs[i] + xs[j] == 2020:
                res = xs[i] * xs[j]
    return res


def gold(i):
    xs = parse(i)
    res = -1
    for i in range(len(xs) - 2):
        for j in range(i + 1, len(xs) - 1):
            for k in range(j + 1, len(xs)):
                if xs[i] + xs[j] + xs[k] == 2020:
                    res = xs[i] * xs[j] * xs[k]
    return res


if __name__ == "__main__":
    e = utils.le(1)
    print(silver(e))
    i = utils.li(1)
    print(silver(i))
    e = utils.le(1)
    print(gold(e))
    i = utils.li(1)
    print(gold(i))
