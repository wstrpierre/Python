def solve(data):
    seen, mem, n = {0: data}, [*data], len(data)
    for step in range(1000000):
        m, _, k = max((x, -i, i) for i, x in enumerate(mem))
        mem[k] = 0
        for j in range(k + 1, k + m + 1):
            mem[j % n] += 1
        if tuple(mem) in seen:
            return step - seen[tuple(mem)]
        else:
            seen[tuple(mem)] = step
    return 0


DATA0 = 0, 2, 7, 0

DATA = 4, 10, 4, 1, 8, 4, 9, 14, 5, 1, 14, 15, 0, 15, 3, 5


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
