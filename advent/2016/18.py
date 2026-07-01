import numpy as np
from scipy.ndimage import convolve

N = 400_000


def solve(data):
    seq, n = np.array([*map('^'.__eq__, data)]), 0
    for _ in range(N):
        n += seq.sum()
        # print(seq * 1)
        seq = np.isin(convolve(seq, [1, 2, 4], int, 'constant', 0), (1, 3, 4, 6))
        # raise ValueError
    return N * len(seq) - n


DATA0 = '.^^.^.^^^^'

DATA = '.^^.^^^..^.^..^.^^.^^^^.^^.^^...^..^...^^^..^^...^..^^^^^^..^.^^^..^.^^^^.^^^.^...^^^.^^.^^^.^.^^.^.'


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
