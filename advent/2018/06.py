from functools import cache


def solve(data):
    points = [complex(*map(int, row.split(', '))) for row in data.splitlines()]

    @cache
    def get_frontier(p, k):
        if k == 1:
            return [k]
        else:
            if get_frontier(p, k - 1):
                pts = [*(p + complex(k - i, i) for i in range(k)), *(p - complex(k - i, i) for i in range(k)),
                       *(p + complex(i, k - i) for i in range(k)), *(p - complex(i, k - i) for i in range(k))]
                return [x for x in pts if all(abs((q - x).real) + abs((q - x).imag) > k for q in points if q != p)]
            else:
                return []

    @cache
    def get_area_size(p, k):
        if k == 0:
            return 0
        else:
            return get_area_size(p, k - 1) + len(get_frontier(p, k))

    return max(get_area_size(p, 400) for p in points if not get_frontier(p, 400))


DATA0 = '''1, 1
1, 6
8, 3
3, 4
5, 5
8, 9'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    main()
    # main(False)
