import numpy as np
from scipy.ndimage import convolve


def solve(data):
    state = np.array([*map('#'.__eq__, data.split('\n\n')[0].split()[-1])], int)
    masks = tuple(sum((c == '#') * 2 ** k for k, c in enumerate(row.split()[0]))
                  for row in data.split('\n\n')[1].splitlines() if row.split()[-1] == '#')
    for i in range(1000):
        state = np.isin(convolve(np.pad(state, 5), [2 ** k for k in range(5)][::-1]), masks) * 1
        print(i + 1, (np.argwhere(state)[:, 0] - (i + 1) * 5).sum(), 866 + (i + 1) * 80)

    # print(state)
    return (np.argwhere(state)[:, 0] - 20 * 5).sum()


DATA0 = '''initial state: #..#.#..##......###...###

...## => #
..#.. => #
.#... => #
.#.#. => #
.#.## => #
.##.. => #
.#### => #
#.#.# => #
#.### => #
##.#. => #
##.## => #
###.. => #
###.# => #
####. => #'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # 4000000000946 too high
