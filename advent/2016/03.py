def solve(data):
    raw = [[*map(int, row.split())] for row in data.splitlines()]
    raw = [[abc[j] for abc in chunk] for chunk in zip(*(raw[i::3] for i in range(3))) for j in range(3)]
    raw = [sorted(t) for t in raw]
    return sum(sum(t[:-1]) > t[-1] for t in raw)


DATA0 = ''''''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main() # 983 too high
    main(False)
