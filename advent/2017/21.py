import numpy as np
from scipy.ndimage import convolve

START = '.#./..#/###'


def parse_square(seq):
    return np.array([[c == '#' for c in row] for row in seq.split('/')], bool)


def square_id(sq):
    return sum(x * 2 ** k for k, x in enumerate(sq.flat))


def pattern_ids(sq):
    return sorted({square_id(np.rot90(sq0, k)) for sq0 in (sq, sq.T) for k in range(4)})


def solve(data):
    fract = parse_square(START)
    raw = [tuple(map(parse_square, row.split(' => '))) for row in data.splitlines()]
    rules2, rules3 = [None] * 2 ** (2 ** 2), [None] * 2 ** (3 ** 2)
    for sq_in, sq_out in raw:
        rules = rules2 if len(sq_in) == 2 else rules3
        for sq_id in pattern_ids(sq_in):
            rules[sq_id] = sq_out
    # rules2, rules3 = [*dict(sorted(rules2.items()))], dict(sorted(rules3.items()))
    c2, c3 = 2 ** np.array([[0, 1], [2, 3]]), 2 ** np.array([[0, 1, 2], [3, 4, 5], [6, 7, 8]])

    for _ in range(18):
        if len(fract) % 2:
            c, origin, d, rules = c3, 1, 3, rules3
        else:
            c, origin, d, rules = c2, 0, 2, rules2

        ids = convolve(fract * 1, c, origin=origin)[::d, ::d]
        fract = np.concatenate([np.concatenate([rules[i] for i in row], axis=1) for row in ids], axis=0)

    return fract.sum()


DATA0 = '''../.# => ##./#../...
.#./..#/### => #..#/..../..../#..#'''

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
