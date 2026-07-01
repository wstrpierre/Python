def solve1(data):
    return int(f'{data:b}'[1:], 2) * 2 + 1


def solve2(data):
    circle = [*range(data)]
    i = 0
    for k in range(data - 1):
    # for k in range(100):
        j = (i + len(circle) // 2) % len(circle)
        print(len(circle), circle[i], circle[j])
        # print(circle[i], circle[j], circle)
        del circle[j]
        i = (i + (i < j)) % len(circle)
    # print(circle)
    return circle[0] + 1


solve = solve2

DATA0 = 12
DATA = 3017957


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    main()
    # main(False)

# 1_423_634
