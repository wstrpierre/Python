def solve(data):
    n, m = data
    scores, circle, cur, player = [0] * n, [0], 0, 0
    for i in range(1, m):
        if not i % 1000:
            print(i)
        if i % 23:
            cur = (cur + 2) % len(circle)
            circle.insert(cur, i)
        else:
            cur = (cur - 7) % len(circle)
            scores[player] += i + circle.pop(cur)

            pass
        player = (player + 1) % n

    return max(scores)


DATA0 = 13, 7999 * 100

DATA = 439, 71307 * 100


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
