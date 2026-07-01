def is_valid0(ip):
    assert ip[-1] != ']' or ip[0] != '['
    in_bracket, has_abba = False, False
    for i, c in enumerate(ip[:-3]):
        if c == '[':
            in_bracket = True
        elif c == ']':
            in_bracket = False
        else:
            is_abba = c == ip[i + 3] and ip[i + 1] == ip[i + 2] and c != ip[i + 1]
            if in_bracket and is_abba:
                return False
            has_abba |= is_abba
    return has_abba


def is_valid(ip):
    assert ip[-1] != ']' or ip[0] != '['
    in_bracket = False
    bab0, bab1 = set(), set()
    for i, c in enumerate(ip[:-2]):
        if c in '[]':
            in_bracket = not in_bracket
        else:
            if c == ip[i + 2] and ip[i + 1] not in f'[]{c}':
                (bab1 if in_bracket else bab0).add(ip[i:i + 2])

    return bool({x[::-1] for x in bab0} & bab1)


def solve(data):
    return sum(map(is_valid, data.splitlines()))


DATA0 = '''aba[bab]xyz
xyx[xyx]xyx
aaa[kek]eke
zazbz[bzb]cdb'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # 114 too low
