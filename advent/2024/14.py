import numpy as np

# from scipy.stats import skew

N, S = 100, np.array((101, 103))


def solve(data):
    raw = np.array([[[*map(int, part[2:].split(','))] for part in row.split()] for row in data.splitlines()], int)

    # p, v, k = raw[:, 0, :], raw[:, 1, :], np.ones((np.prod(S), len(raw), 2)).cumsum(0)
    sides = [np.sign((p + np.ones((s, len(p)), int).cumsum(0) * v) % s - s // 2)
             for s, (p, v) in zip(S, raw.transpose(1, 2, 0))]
    pos = [(p + np.ones((s, len(p)), int).cumsum(0) * v) % s for s, (p, v) in zip(S, raw.transpose(1, 2, 0))]
    v = pos[0].var(1), pos[1].var(1)
    a = sorted((x0 * x1,i * 103 + j) for i,x0 in enumerate(v[0]) for j,x1 in enumerate(v[1]))
    # pos = p + k * v % S

    #
    # def get_score(k):
    #     return np.prod([((p + k * v) % S - S // 2 * (d0, d1) > 0).all(1).sum() for d0 in (-1, 1) for d1 in (-1, 1)])
    #
    # res = max(range(np.prod(S)), key=get_score)

    # pos = [(p + np.ones((s, len(p)), int).cumsum(0) * v).T % s for s, (p, v) in zip(S, raw.transpose(1, 2, 0))]
    # p, v = raw[:, 0, :].T, raw[:, 1, :].T
    return 0


DATA0 = '''p=0,4 v=3,-3
p=6,3 v=-1,-3
p=10,3 v=-1,2
p=2,0 v=2,-1
p=0,0 v=1,3
p=3,0 v=-2,-2
p=7,6 v=-1,-3
p=3,0 v=-1,-2
p=9,3 v=2,3
p=7,3 v=-1,2
p=2,4 v=2,-3
p=9,5 v=-3,-3'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()     225810288
    main(False)  # 6752 66 86
