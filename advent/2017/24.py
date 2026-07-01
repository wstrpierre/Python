def max_bridge(links, head=0):
    l, s = 0, 0
    for link in links:
        if head in link:
            l0, s0 = max_bridge([*filter(link.__ne__, links)], link[link[0] == head])
            l, s = max((1 + l0, sum(link) + s0), (l, s))
    return l, s


def solve(data):
    pairs = [tuple(map(int, row.split('/'))) for row in data.splitlines()]
    return max_bridge(pairs)


DATA0 = '''0/2
2/2
2/3
3/4
3/5
0/1
10/1
9/10'''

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
