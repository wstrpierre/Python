def solve(data):
    mem, cur = [*map(int, data.splitlines())], 0
    for i in range(100000000):
        x = mem[cur]
        mem[cur] += -1 if x > 2 else 1
        cur += x
        if cur >= len(mem):
            return i + 1
    raise ValueError


DATA0 = '''0
3
0
1
-3'''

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
