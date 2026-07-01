def solve(data):
    points, ids = {}, set()
    data = data.replace(',', ' ').replace('x', ' ').replace(':', '').replace(' @ ', ' ').replace('#', '')
    for row in data.splitlines():
        idx, x0, y0, dx, dy = map(int, row.split())
        ids.add(idx)
        for i in range(dx):
            for j in range(dy):
                p = (x0 + i, y0 + j)
                if p in points:
                    ids -= {idx, points[p]}
                else:
                    points[p] = idx

    return ids.pop()  # too high


DATA0 = ''''''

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
