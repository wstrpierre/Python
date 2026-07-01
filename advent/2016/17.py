from hashlib import md5

DIRS = {'U': -1j, 'D': 1j, 'L': -1, 'R': 1}


def solve(data):
    head = [('', 0j)]
    i = 0
    m = 0
    while head:
        head0 = []
        for path, x in head:
            if x == 3 + 3j:
                # return path
                m = i
            else:
                dirs = [d for c, d in zip(md5((data + path).encode()).hexdigest()[:4], DIRS) if c in 'bcdef']
                head0 += [(path + d, y) for d, y in zip(dirs, map(x.__add__, map(DIRS.get, dirs)))
                          if 0 <= y.real < 4 and 0 <= y.imag < 4]
        head = head0
        i += 1
    return m


DATA0 = 'ulqzkmiv'

DATA = 'vwbaicqe'


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
