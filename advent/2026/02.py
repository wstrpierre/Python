import numpy as np
WP = 'roygbv'

def solve1(data):
    return sum((np.diff(np.array([*map(WP.index, data)]), prepend=0) - 1) % len(WP) + 1)

def solve2(data):
    return len(data) * len(WP) - max(map(WP.index, {*data}))

solve = solve2

DATA0 = '''roygbvroygbvroygbv'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    main()
    # main(False)