def solve(data):
    counts = [{} for _ in range(len(data.splitlines()[0]))]
    for w in data.splitlines():
        for i, c in enumerate(w):
            counts[i][c] = counts[i].get(c, 0) + 1
    res = ''
    for cnt in counts:
        res += max((-v, k) for k, v in cnt.items())[1]
    return res


DATA0 = '''eedadn
drvtee
eandsr
raavrd
atevrs
tsrnev
sdttsa
rasrtv
nssdts
ntnada
svetve
tesnvt
vntsnd
vrdear
dvrsen
enarar'''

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
