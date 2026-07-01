def solve(data):
    def score(seq):
        n, m = next(seq), next(seq)
        nodes = [score(seq) for _ in range(n)]
        meta = [next(seq) for _ in range(m)]
        if n:
            return sum(nodes[i - 1] for i in meta if 0 < i <= n)
        else:
            return sum(meta)
        # return sum(score(seq) for _ in range(nodes)) + sum(next(seq) for _ in range(meta))

    return score(map(int, data.split()))


DATA0 = '2 3 0 3 10 11 12 1 1 0 1 99 2 1 1 2'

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
