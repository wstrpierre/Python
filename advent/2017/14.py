import numpy as np


def knot(key):
    seq, n = [*map(ord, key), 17, 31, 73, 47, 23], 256
    mem, skip, i = [*range(n)], 0, 0
    for _ in range(64):
        for x in seq:
            mem[:x] = mem[:x][::-1]
            mem = mem[(skip + x) % n:] + mem[:(skip + x) % n]
            i += skip + x
            skip += 1
    mem = mem[-i % n:] + mem[:-i % n]
    res = ''
    for i in range(16):
        h = 0
        for x in mem[16 * i:16 * (i + 1)]:
            h ^= x
        res += format(h, '02x')
    return format(int(res, 16), '0128b')


def solve(data):
    disk = np.array([[*map('1'.__eq__, knot(f'{data}-{i}'))] for i in range(128)])
    res = 0
    for i in range(128):
        for j in range(128):
            if disk[i, j]:
                res += 1
                head = {(i, j)}
                while head:
                    for x, y in head:
                        disk[x, y] = False
                    head = {(a, b) for x, y in head
                            for a, b in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y))
                            if 0 <= a < 128 and 0 <= b < 128 and disk[a, b]}

    # return sum(knot(f'{data}-{i}').count('1') for i in range(128))
    return res


DATA0 = 'flqrgnkx'

DATA = 'wenycdww'


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
