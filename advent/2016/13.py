def solve(data):
    n, (x_tgt, y_tgt) = data

    def is_open(x, y):
        return not format(x * x + 3 * x + 2 * x * y + y + y * y + n, 'b').count('1') % 2 and x >= 0 and y >= 0

    print('\n'.join(''.join('#.'[is_open(x, y)] for x in range(10)) for y in range(7)))

    frontier, t, visited = {(1, 1)}, 0, {(1, 1)}
    for _ in range(50):
        frontier = {p for x, y in frontier for p in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))}
        frontier = {p for p in frontier - visited if is_open(*p)}
        visited |= frontier
        # t += 1

    return len(visited)


DATA0 = 10, (7, 4)

DATA = 1350, (31, 39)


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
