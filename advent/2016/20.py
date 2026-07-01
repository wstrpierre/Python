M = 4294967295


def solve(data):
    blocked = [tuple(map(int, row.split('-'))) for row in data.splitlines()]
    blocked = sorted(blocked)
    i, res = 0, 0
    for a, b in blocked:
        res += max(0, a - i - 1)
        i = max(i, b)
    return res + M - i


DATA0 = '''5-8
0-2
4-7'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # 1770166 too low
