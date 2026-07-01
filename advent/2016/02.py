PAD = {(-2, 0): '1',
       (-1, -1): '2',
       (-1, 0): '3',
       (-1, 1): '4',
       (0, -2): '5',
       (0, -1): '6',
       (0, 0): '7',
       (0, 1): '8',
       (0, 2): '9',
       (1, -1): 'A',
       (1, 0): 'B',
       (1, 1): 'C',
       (2, 0): 'D'}


def solve(data):
    i, j, x = 0, -2, ''
    for row in data.splitlines():
        for c in row:
            i0, j0 = i, j
            if c == 'U':
                i -= 1
            elif c == 'D':
                i += 1
            elif c == 'L':
                j -= 1
            elif c == 'R':
                j += 1
            else:
                raise ValueError(c)

            if abs(i) + abs(j) > 2:
                i, j = i0, j0
        x += PAD[i, j]
    return x


DATA0 = '''ULL
RRDDD
LURDL
UUUUD'''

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
