import numpy as np

R, C = 3, 7
R, C = 6, 50


def solve(data):
    grid = np.zeros((R, C), dtype=bool)
    for row in data.splitlines():
        print(row)
        if row.startswith('rect'):
            c, r = map(int, row.split()[1].split('x'))
            grid[:r, :c] = True
        else:
            parts = row.split()
            i, h = int(parts[2].split('=')[1]), -int(parts[-1])
            if parts[1] == 'row':
                h %= C
                grid[i, :] = [*grid[i, h:], *grid[i, :h]]
            else:
                h %= R
                grid[:, i] = [*grid[h:, i], *grid[:h, i]]

        print('\n'.join(''.join(map('.#'.__getitem__, row)) for row in grid))
    return grid.sum()


DATA0 = '''rect 3x2
rotate column x=1 by 1
rotate row y=0 by 4
rotate column x=1 by 1'''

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
