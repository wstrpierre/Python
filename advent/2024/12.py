import numpy as np
from scipy.ndimage import convolve


def solve(data):
    grid = np.pad(np.array([[*map(ord, row)] for row in data.split()], np.uint8) - ord('A') + 1, 1)
    plot_ids = np.zeros(grid.shape, int)
    plots = np.zeros(grid.shape,object)
    links = []

    def flood_fill(p):
        pass
    # for i, row in enumerate(grid[1:-1], 1):
    #     for j, x in enumerate(row[1: -1], 1):
    #         for p in ((i - 1, j), (i, j - 1)):
    #             pass
    #             # if grid[p] == x:
    #             #     links.append(((i, j), p))
    #             #     links.append((p, (i, j)))

    return 0


DATA1 = '''RRRRIICCFF
RRRRIICCCF
VVRRRCCFFF
VVRCCCJFFF
VVVVCJJCFE
VVIVCCJJEE
VVIIICJJEE
MIIIIIJJEE
MIIISIJEEE
MMMISSJEEE'''

DATA2 = '''EEEEE
EXXXX
EEEEE
EXXXX
EEEEE'''

DATA3 = '''AAAAAA
AAABBA
AAABBA
ABBAAA
ABBAAA
AAAAAA'''

DATA0 = DATA1
DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # 891264 too high
