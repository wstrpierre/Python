def solve(data):
    m = [sorted({*map(int, row.split())}) for row in data.splitlines()]
    return sum((not y % x) * y //    x for r in m for i, x in enumerate(r[:-1]) for y in r[i + 1:])


DATA0 = '''5 9 2 8
9 4 7 3
3 8 6 5'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
