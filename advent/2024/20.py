from array import array

import numpy as np
from scipy.ndimage import convolve
from scipy.sparse.csgraph import dijkstra
from scipy.sparse import coo_matrix

def solve(data):
    raw = np.array([[*row] for row in data.split()], 'U1')
    n, (start, end) = len(raw), (tuple(np.argwhere(raw == c)[0]) for c in 'SE')
    grid, id_map = raw != '#', np.ones(raw.shape, int).cumsum().reshape(raw.shape)
    nb_map = convolve(grid, [[0, 1, 0], [2, 0, 8], [0, 4, 0]], int)
    return 0


DATA0 = '''###############
#...#...#.....#
#.#.#.#.#.###.#
#S#...#.#.#...#
#######.#.#.###
#######.#.#...#
#######.#.###.#
###..E#...#...#
###.#######.###
#...###...#...#
#.#####.#.###.#
#.#...#.#.#...#
#.#.#.#.#.#.###
#...#...#...###
###############'''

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
