import utils
import collections


def parse(i):
    lines = i.splitlines()
    res = []
    for line in lines:
        data = line.split()
        l, h = [int(x) for x in data[0].split("-")]
        c = data[1][0]
        s = data[2]
        res.append((l, h, c, s))
    return res


def silver(i):
    xs = parse(i)
    res = 0
    for x in xs:
        l, h, c, s = x
        count = collections.Counter(s).get(c, 0)
        if count >= l and count <= h:
            res += 1
    return res


def gold(i):
    xs = parse(i)
    res = 0
    for x in xs:
        l, h, c, s = x
        if (s[l - 1] == c) ^ (s[h - 1] == c):
            res += 1
    return res


if __name__ == "__main__":
    e = utils.le(2)
    print(silver(e))
    i = utils.li(2)
    print(silver(i))
    e = utils.le(2)
    print(gold(e))
    i = utils.li(2)
    print(gold(i))
