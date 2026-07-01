import numpy as np
from heapq import heappop, heappush
from functools import cache

X, Y = 48271, 16807
M = 20183


def solve(data):
    depth, (x_tgt, y_tgt) = data

    risks = np.zeros(((x_tgt + 1)*2, (y_tgt + 1) * 100), int)

    for x in range(risks.shape[0]):
        for y in range(risks.shape[1]):
            if 0 in (x, y) == (0, 0):
                geo = x * X + y * Y
            else:
                geo = risks[x - 1, y] * risks[x, y - 1]
            risks[x, y] = (geo + depth) % M

    risks %= 3

    dists = np.zeros((*risks.shape, 3), int) -1
    head, d = (0, 0, 1), 0
    # dists[head] = 0
    # heads = []
    #
    # while head != (x_tgt, y_tgt, 1):
    #     x, y, k = head
    #     k0, d0 = (2 * risks[x, y] - k) % 3, d + 7
    #     if not 0 <= dists[x, y, k0] <= d0:
    #         heappush(heads, (d0, (x, y, k0)))
    #         dists[x, y, k0] = d0
    #
    #     for x0, y0 in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
    #         if x0 >= 0 and y0 >= 0 and risks[x0, y0] != k and not 0 <= dists[x0, y0, k] <= d + 1:
    #             heappush(heads, (d + 1, (x0, y0, k)))
    #             dists[x0, y0, k] = d + 1
    #
    #     d, head = heappop(heads)

    # print('\n'.join(''.join('.=|'[c] for c in row) for row in risks))
    # raise ValueError
    return d


DATA0 = 510, (10, 10)
DATA = 5616, (785, 10)


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # 216006 too high
    # main()
    main(False)
