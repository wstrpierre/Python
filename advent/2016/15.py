from math import lcm


def solve(data):
    c0, t0 = 1, 0
    for i, (c, s) in enumerate((map(int, row[:-1].split()[3::8]) for row in data.splitlines()), 1):
        t0, c0 = next(t0 + k * c0 for k in range(0, max(c0, c)) if not (t0 + k * c0 + i + s) % c), lcm(c0, c)
    return t0


DATA0 = '''Disc #1 has 5 positions; at time=0, it is at position 4.
Disc #2 has 2 positions; at time=0, it is at position 1.'''

DATA = '''Disc #1 has 13 positions; at time=0, it is at position 10.
Disc #2 has 17 positions; at time=0, it is at position 15.
Disc #3 has 19 positions; at time=0, it is at position 17.
Disc #4 has 7 positions; at time=0, it is at position 1.
Disc #5 has 5 positions; at time=0, it is at position 0.
Disc #6 has 3 positions; at time=0, it is at position 1.
Disc #7 has 11 positions; at time=0, it is at position 0.'''


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
