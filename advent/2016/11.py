import numpy as np


def is_valid(s):
    return all(s[i * 2] == x or all(x != y for j, y in enumerate(s[::2]) if i != j) for i, x in enumerate(s[1::2]))


def solve(data):
    data = data.replace('and ', '').replace('nothing relevant', '').replace('-compatible', '')
    init = dict(sorted((k, i) for i, row in enumerate(data.split('\n'))
                       for k in map(tuple, map(str.split, row.split(' contains')[1][:-1].split('a ')[1:]))))
    frontier, visited, t = {(tuple(init.values()) + (0, 0, 0, 0), 0)}, set(), 0
    while frontier:
        visited |= frontier
        frontier0 = set()
        t += 1
        for state, floor in frontier:
            items = [i for i, f in enumerate(state) if floor == f]
            pairs = [(i, j) for i in items for j in items if i <= j]

            for f in (floor - 1, floor + 1):
                if 0 <= f < 4:
                    for p in pairs:
                        state0 = tuple(f if i in p else f0 for i, f0 in enumerate(state))
                        if all(s == 3 for s in state0):
                            return t
                        if is_valid(state0) and (state0, f) not in visited:
                            frontier0.add((state0, f))
        frontier = frontier0
    return 0


DATA0 = '''The first floor contains a hydrogen-compatible microchip and a lithium-compatible microchip.
The second floor contains a hydrogen generator.
The third floor contains a lithium generator.
The fourth floor contains nothing relevant.'''

DATA = '''The first floor contains a thulium generator, a thulium-compatible microchip, a plutonium generator, and a strontium generator.
The second floor contains a plutonium-compatible microchip and a strontium-compatible microchip.
The third floor contains a promethium generator, a promethium-compatible microchip, a ruthenium generator, and a ruthenium-compatible microchip.
The fourth floor contains nothing relevant.'''


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
