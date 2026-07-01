from functools import cache

import numpy as np
from scipy.ndimage import convolve

N=200
def solve1(data):
    grid = np.array([[c == '#' for c in row] for row in data.split()])
    w = 2 ** np.arange(grid.size).reshape(grid.shape)
    visited, rating = set(), (grid * w).sum()
    while rating not in visited:
        visited.add(rating)
        nbs = convolve(grid, [[0, 1, 0], [1, 0, 1], [0, 1, 0]], int, 'constant', False)
        grid = ~grid & np.isin(nbs, (1, 2)) | grid & (nbs == 1)
        rating = (grid * w).sum()
    return rating


@cache
def get_neighbors(x0, y0):
    points = {(5 * x0 + i, 5 * y0 + j) for i in range(5) for j in range(5)}
    raw = {(i, j) for x, y in points for i, j in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))}

    def transform(i, j):
        if 0 <= i < 25 and 0 <= j < 25:
            if (i // 5, j // 5) == (2, 2):
                return -1, (i % 5, j % 5)
            else:
                return 0, (i // 5, j // 5)
        else:
            return 1, (2 + i // 25, 2 + j // 25)

    return {(lvl, (i, j)) for lvl, (i, j) in map(transform, *zip(*raw)) if (i, j) != (x0, y0)}


# NEIGHBORS = {(i, j): get_neighbors(i, j) for i in range(5) for j in range(5) if (i, j) != (2, 2)}


def solve(data):
    bugs = {(0, (i, j)) for i, row in enumerate(data.split()) for j, c in enumerate(row) if c == '#'}

    for _ in range(N):
        nb_map, deaths = {}, set()
        for bug in bugs:
            lvl0, xy0 = bug
            nbs = {((lvl + lvl0), (x, y)) for lvl, (x, y) in get_neighbors(*xy0)}
            if len(nbs & bugs) != 1:
                deaths.add(bug)
            for nb in nbs - bugs:
                nb_map[nb] = nb_map.get(nb, 0) + 1
        bugs |= {nb for nb, k in nb_map.items() if k in (1, 2)}
        bugs -= deaths

    return len(bugs)


DATA0 = '''....#
#..#.
#..##
..#..
#....'''

DATA = '''#.#..
.#.#.
#...#
.#..#
##.#.'''


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
