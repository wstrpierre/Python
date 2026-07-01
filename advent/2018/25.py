import numpy as np
from scipy.spatial import distance_matrix


def solve(data):
    stars = np.array([[*map(int, row.split(','))] for row in data.splitlines()])
    links = np.array([abs(stars - star).sum(1) <= 3 for star in stars])
    # pairs = sorted([(i, j) for i, j in np.argwhere(links) if i >= j])
    mask_grp = links.sum(0) > 1
    links = links[mask_grp][:, mask_grp]
    pairs = np.argwhere(links)
    pairs = pairs[pairs[:, 0] < pairs[:, 1]]

    groups = []

    for i, j in pairs:
        grp0 = set()
        for grp in groups:
            if {i, j} & grp:
                if grp0:
                    grp0 |= grp
                    grp.clear()
                else:
                    grp0 = grp
                    grp |= {i, j}
        if grp0:
            groups = [grp for grp in groups if grp]
        else:
            groups.append({i, j})

    return len(groups) + sum(~mask_grp)

DATA0 = '''0,0,0,0
 3,0,0,0
 0,3,0,0
 0,0,3,0
 0,0,0,3
 0,0,0,6
 9,0,0,0
12,0,0,0'''

DATA1 = '''1,-1,-1,-2
-2,-2,0,1
0,2,1,3
-2,3,-2,1
0,2,3,-2
-1,-1,1,-2
0,-2,-1,0
-2,2,3,-1
1,2,2,0
-1,-2,0,-2'''

DATA2 = '''1,-1,0,1
2,0,-1,0
3,2,-1,0
0,0,3,1
0,0,-1,-1
2,3,-2,0
-2,2,0,0
2,-2,0,-1
1,-1,0,-1
3,2,0,2'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA2 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main() # 655 too high
    main(False)
