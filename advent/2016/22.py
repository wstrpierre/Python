import numpy as np
from matplotlib.style.core import available


def solve(data):
    grid = {}
    for row in data.splitlines()[2:]:
        path, *mem = row.split()[:4]
        x, y = (int(xy[1:]) for xy in path.split('-')[1:])
        grid[x, y] = tuple(int(m[:-1]) for m in mem)

    x_max, y_max = max(grid)
    size, used = (np.array([[grid[x, y][k] for y in range(y_max + 1)] for x in range(x_max + 1)], int) for k in (0, 1))

    for x in range(x_max + 1):
        for y in range(y_max + 1):
            if used[x, y]:
                nbs = [(x0, y0) for x0, y0 in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y))
                       if 0 <= x0 <= x_max and 0 <= y0 <= y_max]
                for x0, y0 in nbs:
                    if used[x, y] < size[x, y] - used[x0, y0]:
                        print(f'{x} {y} ({used[x, y]}/{size[x, y]}) => {x0} {y0} ({used[x0, y0]}/{size[x0, y0]})')

    print(used[used > 0].min())
    print(used[used < 400].max())
    print(size.min())
    print(size[size < 400].max())
    print((size - used)[used > 0].max())
    print((used==0).sum())
    print(np.argwhere(used==0)[0])
    print(16+12+22+31*5)

    return sum(mem0[1] <= mem1[2] for xy0, mem0 in grid.items() if mem0[1] for xy1, mem1 in grid.items() if xy0 != xy1)


DATA0 = '''
Filesystem            Size  Used  Avail  Use%
/dev/grid/node-x0-y0   10T    8T     2T   80%
/dev/grid/node-x0-y1   11T    6T     5T   54%
/dev/grid/node-x0-y2   32T   28T     4T   87%
/dev/grid/node-x1-y0    9T    7T     2T   77%
/dev/grid/node-x1-y1    8T    0T     8T    0%
/dev/grid/node-x1-y2   11T    7T     4T   63%
/dev/grid/node-x2-y0   10T    6T     4T   60%
/dev/grid/node-x2-y1    9T    8T     1T   88%
/dev/grid/node-x2-y2    9T    6T     3T   66%'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # 183/195 too low
