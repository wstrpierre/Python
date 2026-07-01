import numpy as np
from functools import cache
from math import lcm, gcd


def solve1(data):
    res = 0
    for s_tgt, *s_buttons, _ in map(str.split, data.splitlines()):
        tgt = sum((c == '#') * 2 ** k for k, c in enumerate(s_tgt[1:-1]))
        buttons = [sum(2 ** k for k in map(int, btn[1:-1].split(','))) for btn in s_buttons]
        head, seen = {0}, {0}
        while tgt not in head:
            head = {state ^ btn for state in head for btn in buttons} - seen
            seen |= head
            res += 1
    return res


DEFAULT = 1_000_000_000


def find_min(tgt, buttons, x0, kern):
    x0 *= ~np.isclose(x0, 0)
    if len(kern):
        v, *kern = kern
        j = np.argmin(np.isclose(v, 0))
        if all(x0[:j] >= 0) and np.allclose(x0[:j], x0[:j].round()):
            m = min(tgt[buttons[j] > 0])
            x0 -= x0[j] * v
            return min(find_min(tgt, buttons, x0 + k * v, kern) for k in range(m + 1))
        else:
            return DEFAULT
    else:
        return int(round(sum(x0), 0)) if all(x0 >= 0) and np.allclose(x0, x0.round()) else DEFAULT


def solve_row(row):
    *raw_buttons, tgt = map(np.array, ([*map(int, part[1:-1].split(','))] for part in row.split()[1:]))
    buttons = np.array([[i in btn for i in range(len(tgt))] for btn in sorted(raw_buttons, key=len, reverse=True)], int)
    u, s, v = np.linalg.svd(buttons, True)
    base = ~np.isclose(s, 0)
    s, v, (u, kern) = np.diag(base / (s + ~base)), v[:len(s)].T, (u.T[:len(s)], u.T[sum(base):])
    x0 = tgt @ v @ s @ u

    for i, v in enumerate(kern):
        j = i + np.argmin(np.isclose(kern[i:, i:], 0).all(0))
        v += kern[i + np.argmin(np.isclose(kern[i:, j], 0))]
        v /= v[j]
        kern -= np.diag((np.arange(len(kern)) != i) * kern[:, j]) @ (v * np.ones_like(kern))
    kern *= ~np.isclose(kern, 0)
    return find_min(tgt, buttons, x0, kern)


def solve2(data):
    for i, row in enumerate(data.splitlines()):
        print(i, solve_row(row), row)
    # print('\n'.join(map(str, map(solve_row, data.splitlines()))))
    return sum(map(solve_row, data.splitlines()))


solve = solve2

DATA0 = '''[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}'''

# DATA0 = '''[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}'''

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
