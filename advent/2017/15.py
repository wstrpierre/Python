F = 2147483647
M = 5_000_000
A, B = 16807, 48271
DATA0 = 65, 8921
DATA = 634, 301
K = 2 ** 16


def gen(x, factor, m=1, n=M):
    while n:
        x *= factor
        x %= F
        if not x % m:
            yield x
            n -= 1


def solve(data):
    return sum(not (x - y) % K for x, y in zip(gen(data[0], A, 4), gen(data[1], B, 8)))


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
