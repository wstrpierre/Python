def parse(seq):
    res, bracket, n_buffer, n_repeat, buffer = 0, 0, 0, 0, ''
    for c in seq:
        if bracket:
            if c == ')':
                bracket = 0
            elif c == 'x':
                bracket = 2
            else:
                if bracket == 1:
                    n_buffer = n_buffer * 10 + int(c)
                if bracket == 2:
                    n_repeat = n_repeat * 10 + int(c)
        elif n_buffer:
            buffer += c
            if len(buffer) == n_buffer:
                res += parse(buffer) * n_repeat
                n_buffer, n_repeat, buffer = 0, 0, ''
        else:
            if c == '(':
                bracket = 1
            else:
                res += 1
    return res


def solve0(data):
    res = ''
    bracket = 0
    n_buffer = 0
    buffer = ''
    n_repeat = 0
    for c in data:
        if bracket:
            if c == ')':
                bracket = 0
            elif c == 'x':
                bracket = 2
            else:
                if bracket == 1:
                    n_buffer = n_buffer * 10 + int(c)
                if bracket == 2:
                    n_repeat = n_repeat * 10 + int(c)
        elif n_buffer:
            buffer += c
            if len(buffer) == n_buffer:
                res += buffer * n_repeat
                n_buffer, n_repeat, buffer = 0, 0, ''
        else:
            if c == '(':
                bracket = 1
            else:
                res += c
    return res


def solve(data):
    return parse(iter(data))


DATA0 = '(25x3)(3x3)ABC(2x3)XY(5x2)PQRSTX(18x9)(3x2)TWO(5x7)SEVEN'

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # 172 too low
