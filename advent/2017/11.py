HEX = ['n', 'ne', 'se', 's', 'sw', 'nw']


def solve(data):
    steps, dists = [0] * 6, []
    for p in map(HEX.index, data.split(',')):
        if steps[p - 3]:
            steps[p - 3] -= 1
        elif steps[p - 1] and steps[p - 2]:
            steps[p - 1] += 1
            steps[p - 2] -= 1
        elif steps[p - 5] and steps[p - 4]:
            steps[p - 5] += 1
            steps[p - 4] -= 1
        else:
            steps[p] += 1
        dists.append(sum(steps))
    return dists[-1], max(dists)


DATA0 = '''se,sw,se,sw,sw'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main() # 1557 too low / 2116 too high
    main(False)
