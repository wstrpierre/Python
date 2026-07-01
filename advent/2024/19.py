import re


def solve(data):
    pattern, words = re.compile('^(' + data.split('\n\n')[0].replace(', ', '|') + ')+$'), data.split('\n\n')[1].split()

    res = 0
    # pattern.match()
    return sum(bool(pattern.match(w)) for w in words)


DATA0 = '''r, wr, b, g, bwu, rb, gb, br

brwrr
bggr
gbbr
rrbgbr
ubwu
bwurrg
brgr
bbrgwb'''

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
