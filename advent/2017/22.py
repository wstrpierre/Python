N = 10000000

TURNS = [1j, 1, -1j, -1]


def solve(data):
    rows = data.splitlines()
    n, x, v, res = len(rows) // 2, 0, -1, 0
    # infected = {complex(i - n, j - n) for i, row in enumerate(rows) for j, c in enumerate(row) if c == '#'}
    states = {complex(i - n, j - n): 2 for i, row in enumerate(rows) for j, c in enumerate(row) if c == '#'}
    for _ in range(N):
        state = states.get(x, 0)
        v *= TURNS[state]
        states[x] = (state + 1) % 4
        x += v
        res += state == 1
    return res


DATA0 = '..#\n#..\n...'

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
