import numpy as np

'''0:
..#
.##
###

1:
##.
.##
..#

2:
##.
.##
###

3:
###
#.#
#.#

4:
.##
.##
###

5:
#.#
###
#.#
'''

PATTERNS = {
    # (0, 1, 4): (3, 6),
    # (0, 0): (3, 4),
}
    

def solve(data):
    *patterns, rules = map(str.splitlines, data.replace(':', '').replace('x', ' ').split('\n\n'))

    patterns = np.array([[[*map('#'.__eq__, r)] for r in p[1:]] for p in patterns])
    rules = [[r[:2], r[2:]] for r in ([*map(int, row)] for row in map(str.split, rules))]

    def can_fit(rule):
        g, items = rule
        n_items = sum(x * p.sum() for x, p in zip(items, patterns))
        n_grid = g[0] * g[1]
        n_grid_full = (g[0] - g[0] % 3) * (g[1] - g[1] % 3)
        n_items_full = sum(items) * 9
        if n_grid_full >= n_items_full:
            return True
        elif n_items > n_grid:
            return False
        else:

            print('Uncertain\t', g, items)
            return False

    return sum(map(can_fit, rules))


DATA0 = '''0:
###
##.
##.

1:
###
##.
.##

2:
.##
###
##.

3:
##.
###
##.

4:
###
#..
###

5:
###
.#.
###

4x4: 0 0 0 0 2 0
12x5: 1 0 1 0 2 2
12x5: 1 0 1 0 3 2'''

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
