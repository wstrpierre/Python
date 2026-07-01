def solve(data):
    firewall = dict(map(int, row.split(': ')) for row in data.splitlines())
    # return sum((not i % (depth * 2 - 2)) * i * depth for i, depth in firewall.items())
    for s in range(10000000):
        if all((s + i) % (depth * 2 - 2) for i, depth in firewall.items()):
            return s


DATA0 = '''0: 3
1: 2
4: 4
6: 4'''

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
