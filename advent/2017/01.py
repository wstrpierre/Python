def solve(data):
    return sum((c0 == c1) * int(c0) for c0, c1 in zip(data, (*data[len(data) // 2:], *data[:len(data) // 2])))


DATA0 = '''91212129'''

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
