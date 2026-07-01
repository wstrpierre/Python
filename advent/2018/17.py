import numpy as np


def display(grid):
    used = np.argwhere(np.isin(grid, [1, 2]))
    xy_min, xy_max = np.maximum(used.min(0) - 1, 0), used.max(0) + 2
    grid = grid[xy_min[0]:xy_max[0], xy_min[1]:xy_max[1]]
    print('\n+' + '-' * 50 + '+\n' + '\n'.join(''.join(map(' |~#'.__getitem__, row)) for row in grid) + '\n\n')


def solve(data):
    gen = ([[*map(int, slc[2:].split('..'))] for slc in sorted(row.split(', '))] for row in data.splitlines())
    walls = np.array([(i, j) for x, y in gen for i in range(y[0], y[-1] + 1) for j in range(x[0], x[-1] + 1)])
    x_min, y_max, y_min = min(walls[:, 1]) - 1, max(walls[:, 0]) + 1, min(walls[:, 0])
    walls[:, 1] -= min(walls[:, 1]) - 1
    grid = np.zeros(walls.max(0) + 1, int)
    grid[tuple(walls.T)] = 3
    src = 0, 500 - x_min
    head = [src]
    grid[src] = 1

    def run_flow(y0, x0):
        bottom = y0
        while bottom + 1 < y_max and not grid[bottom + 1, x0]:
            bottom += 1
            grid[bottom, x0] = 1

        if bottom + 1 == y_max or grid[bottom + 1, x0] == 1:
            return

        for y in [*range(y0 + 1, bottom + 1)][::-1]:
            left, right = x0, x0
            while grid[y + 1, left] > 1 and not grid[y, left - 1]:
                left -= 1
                grid[y, left] = 1
                if not grid[y + 1, left]:
                    run_flow(y, left)

            while grid[y + 1, right] > 1 and not grid[y, right + 1]:
                right += 1
                grid[y, right] = 1
                if not grid[y + 1, right]:
                    run_flow(y, right)

            if grid[y, left - 1] == 3 and grid[y, right + 1] == 3:
                grid[y, left: right + 1] = 2
            else:
                grid[y0:y, x0] = 1
                grid[y, left: right + 1] = 1
                for x in (left, right):
                    if not grid[y + 1, x]:
                        run_flow(y, x)
        return []

    run_flow(*src)

    # display(grid)

    return np.isin(grid, (2, 2)).sum() # - y_min

DATA0 = '''x=495, y=2..7
y=7, x=495..501
x=501, y=3..7
x=498, y=2..4
x=506, y=1..2
x=498, y=10..13
x=504, y=10..13
y=13, x=498..504'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # Too high 36789
