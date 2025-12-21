import utils
import re


def parse(i):
    data = i.split("\n\n")
    passports = []
    for d in data:
        passport = {}
        entries = d.split()
        for e in entries:
            x = e.split(":")
            passport[x[0]] = x[1]
        passports.append(passport)
    return passports


def valid_passport(passport):
    fields = ["byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"]
    return all([x in passport for x in fields])


def silver(i):
    passports = parse(i)
    return sum([valid_passport(x) for x in passports])


def gold_valid(passport):
    def four_digits(field, low, high):
        x = passport.get(field)
        return x and re.fullmatch(r"\d{4}", x) and int(x) >= low and int(x) <= high

    def hgt():
        x = passport.get("hgt", "")
        m = re.fullmatch(r"\d+(cm|in)", x)
        if not m:
            return False
        n = int(x[:-2])
        if m.group(1) == "cm":
            return n >= 150 and n <= 193
        else:
            return n >= 59 and n <= 76

    def hcl():
        x = passport.get("hcl", "")
        return re.fullmatch(r"#[0-9a-f]{6}", x)

    def ecl():
        x = passport.get("ecl", "")
        return x in ["amb", "blu", "brn", "gry", "grn", "hzl", "oth"]

    def pid():
        x = passport.get("pid", "")
        return re.fullmatch(r"\d{9}", x)

    return all([four_digits("byr", 1920, 2002), four_digits("iyr", 2010, 2020), four_digits("eyr", 2020, 2030), hgt(), hcl(), ecl(), pid()])


def gold(i):
    passports = parse(i)
    return sum([gold_valid(x) for x in passports])


if __name__ == "__main__":
    e = utils.le(4)
    print(silver(e))
    i = utils.li(4)
    print(silver(i))
    e = utils.lei(4, 2)
    print(gold(e))
    print(gold(i))
