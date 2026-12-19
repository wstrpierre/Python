from collections import Counter
from math import prod

def solve1(data):
    return prod(x for x,_ in Counter(map(int, data.split())).most_common(3))

def solve2(data):
    return prod(x for x,_ in Counter(map(int, data.split())).most_common()[-3:])

solve = solve2

DATA0 = '''57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76'''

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
