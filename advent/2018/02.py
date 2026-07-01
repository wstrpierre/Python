from math import prod


def solve(data):
    for w0 in data.split():
        for w1 in data.split():
            if sum(c0 != c1 for c0, c1 in zip(w0, w1)) == 1:
                return ''.join(c0 for c0, c1 in zip(w0, w1) if c0 == c1)
    # return prod(sum(any([row.count(c) == x for c in {*row}]) for row in data.split()) for x in (2, 3))


DATA0 = ''''''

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
