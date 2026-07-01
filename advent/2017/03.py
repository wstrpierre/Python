import numpy as np


def solve1(x):
    n = int(((x - 1) ** .5 + 1) / 2)
    return n + abs(n - (x - 4 * n * (n - 1) - 1) % (2 * n))


def solve2(n):
    # d = int((n ** .5 + 1) / 2)
    # y = abs(x - (n - 4 * x * (x - 1)) % (2 * x))
    d = int(((n ** .5) + 1) / 2 + 1)
    m = np.zeros((2 * d + 1, 2 * d + 1), int)

    buffer, z, d = {0: 1}, 0, 1

    for k in range(100):
        buffer[z] = sum(buffer.get(z + i + j * 1j, 0) for i in range(-1, 2) for j in range(-1, 2))
        if buffer[z] >= n:
            return buffer[z]
        if z + d * 1j not in buffer:
            d *= 1j
        z += d

    return 0


DATA0 = 1024

DATA = 347991

def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve2(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
