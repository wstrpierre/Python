import numpy as np
from scipy.optimize import minimize
from scipy.linalg import inv


def sigmoid(x):
    return 1 / (1 + np.exp(-x / 1e7))


def inter_sq(sq0, sq1):
    x0 = sq0[0]
    v00 = sq0[1] - x0
    m00 = max(abs(v00))
    v00 = v00 // m00
    v01 = sq0[2] - x0
    m01 = max(abs(v01))
    v01 = v01 // m01

    x1 = sq1[0]
    v10 = sq1[1] - x1
    m10 = max(abs(v10))
    v10 = v10 // m10
    v11 = sq1[2] - x1
    m11 = max(abs(v11))
    v11 = v11 // m11

    if (v00 == v10).all():
        a, a0, a1, m0, m1, r0, r1 = v00, v01, v11, m00, m10, m01, m11
    elif (v00 == v11).all():
        a, a0, a1, m0, m1, r0, r1 = v00, v01, v10, m00, m11, m01, m10
    elif (v01 == v10).all():
        a, a0, a1, m0, m1, r0, r1 = v01, v00, v11, m01, m10, m00, m11
    elif (v01 == v11).all():
        a, a0, a1, m0, m1, r0, r1 = v01, v00, v10, m01, m11, m00, m10
    else:
        return ()

    if (a0 == a1).all():
        return ()
    else:
        return a, a0, a1, m0, m1, r0, r1


def inter_man(pos0, r0, pos1, r1):
    inter = set()

    d = pos1 - pos0
    v = d // abs(d)

    for i in range(3):
        for j in range(1, 3):
            r = r0
            a = np.zeros(3, int)
            for k in range(3):
                kk = (i + k * j) % 3
                a[kk] = v[kk] * min(abs(d[kk]), r)
                r -= min(abs(d[kk]), r)
            inter.add(tuple(pos0 + a))

    d = pos0 - pos1
    v = d // abs(d)
    for i in range(3):
        for j in range(1, 3):
            r = r1
            a = np.zeros(3, int)
            for k in range(3):
                kk = (i + k * j) % 3
                a[kk] = v[kk] * min(abs(d[kk]), r)
                r -= min(abs(d[kk]), r)
            inter.add(tuple(pos1 + a))
    inter = [np.array(vv, int) for vv in sorted(inter)]

    for p in inter:
        assert abs(p - pos0).sum() == r0
        assert abs(p - pos1).sum() == r1
    # if len(inter) != 4:
    #     print(f'Inter != 4: {len(inter)}')
    return inter


def get_segment(a, a0, a1, x0, x1):
    tr = (x1 - x0).dot(inv(np.array([a, a0, a1])))
    s0 = x0 + tr[1] * a0
    s1 = x1 - tr[2] * a1
    return s0, s1


def is_coplanar(*xx):
    if len(xx) < 4:
        return True
    else:
        x0, x1, x2, *xx = xx
        o = np.cross(x1 - x0, x2 - x0)
        return not any(o.dot(x - x1) for x in xx)


def solve(data):
    rows = data.replace('pos=<', '').replace('>, r=', ',').splitlines()
    bots = np.array([[*map(int, row.split(','))] for row in rows])
    pos, rad = bots[:, :3], bots[:, 3]
    rad_max = rad.max()
    pos_max = pos[rad == rad.max()][0]

    pos0 = (0, 0, 1)

    overlap = np.array([rad + r - abs(pos - pos0).sum(1) for pos0, r in zip(pos, rad)])
    cross = np.array([abs(pos - pos0).sum(1) <= rad + r for pos0, r in zip(pos, rad)])

    clusters = {(i, j) for i, j in np.argwhere(cross) if j > i}

    clusters = [[]]

    def cost(p):
        return - sigmoid(rad - abs(pos - p).sum(1)).sum()

    res = minimize(cost, pos_max)

    rot = 1 - 2 * np.identity(3, int)
    # for p, r in zip(pos, rad):
    #     sq0 = [[x + (dim == dim0) * sgn * r for dim, x in enumerate(p)] for dim0 in range(3) for sgn in (-1, 1)]
    #     sq = sorted([tuple(rot.dot([x + (dim == dim0) * sgn * r for dim, x in enumerate(p)])) for dim0 in range(3) for sgn in (-1, 1)])
    #     return

    x = res.x.astype(int)
    print(x)

    # for i, row in enumerate(cross):
    #
    #     for cluster in [*clusters]:
    #         if row[cluster].all():
    #             clusters.append([*cluster, i])
    #     print(i, len(clusters))

    # for i in range(2,1000):

    # for pos0, r in zip(pos, rad):
    #     # cross.append(abs(pos - pos0).sum(1) < rad + r)
    #     print((abs(pos - pos0).sum(1) < rad).sum())

    def in_range(p):
        return (abs(pos - p).sum(1) <= rad).sum()

    coverage = [(abs(pos - p).sum(1) <= rad).sum() for p in pos]
    m = max(coverage)
    i_max = coverage.index(m)
    cluster_max = pos[abs(pos - pos[i_max]).sum(1) <= rad]

    mask = cross[abs(pos - pos[i_max]).sum(1) <= rad].all(0)

    print(f'Size: {mask.sum()}')
    p0 = pos[i_max]

    # print(m)
    # print(cross * 1)

    cluster = sorted({*np.argwhere(mask)[:, 0]})

    pairs = {tuple(sorted(map(cluster.__getitem__, xx))) for xx in np.argwhere(overlap[cluster].T[cluster] == 0)}
    pair_set = {x for pair in pairs for x in pair}
    inters = [inter_man(pos[i0], rad[i0], pos[i1], rad[i1]) for i0, i1 in pairs]

    print('Done')

    # for sq in inters:
    #     print(sq)
    #     if len(sq)==4:
    #         print(sq[1]-sq[0])
    #         print(sq[3]-sq[2])
    #         assert (sq[1]-sq[0] == sq[3]-sq[2]).all()
    #
    squares = [sq for sq in inters if (len(sq) == 4) and (sq[1] - sq[0] == sq[3] - sq[2]).all()]

    res = None
    all_points = []
    segments = []
    for sq0 in squares:
        for sq1 in squares:
            if not is_coplanar(*sq0, *sq1):
                res = inter_sq(sq0, sq1)
                if res:
                    a, a0, a1, m0, m1, r0, r1 = res
                    x0, x1 = sq0[0], sq1[0]
                    tr = (x1 - x0).dot(inv(np.array([a, a0, a1]))).astype(int)
                    s0 = x0 + tr[1] * a0
                    s1 = x1 - tr[2] * a1

                    assert ((s1 - s0) == tr[0] * a).all()
                    dd = ((s1 - s0) // max(abs(s1 - s0))).astype(int)
                    dd //= dd[1]
                    print(dd)
                    dist = abs(s1 - s0).max()
                    assert dist < max(m0, m1)
                    assert (a == (0, 1, 1)).all()
                    if not (s0 + dist * a == s1).all():
                        s0, s1 = s1, s0
                        m0, m1 = m1, m0

                    assert (s0 + dist * a == s1).all()

                    assert dist <= m0

                    all_points += [s0, s1]
                    segments.append((s1, s1 + min(m0 - dist, m1) * a))

    sorted_p = sorted((p for inter in inters for p in inter), key=in_range)

    p0, p1 = all_points[:2]
    for p in all_points[2:]:
        if (p != p0).all():
            print((p - p0) / abs(p - p0).max())

    p_max = sorted_p[-6]

    h0 = max([p for p, _ in segments], key=sum)
    h1 = min([p for _, p in segments], key=sum)

    print(h0)
    print(h1)

    hd = max(h1 - h0)
    print(hd)
    m = in_range(p_max)

    # 0 [51507562 21678597 49330980] => 848 No
    # 1 [47092491 20136217 51180503] => 895 No
    # 2 [44389747 23090537 43625105] => 741 No
    # 3 [49914300 20596919 48819396] => 938 Maybe
    # 4 No
    # 5 No

    # p_max = sorted_p[-6]
    # p_max = np.array([49914300, 20596919, 48819396])
    p_max = h0
    m = in_range(p_max)

    ppp = None
    for i in range(hd):
        g = 1
        pp = p_max + dd * g * i
        mm = in_range(pp)
        if mm > m:
            m = mm
            print(f'{pp} => {mm}')
            ppp = pp
        else:
            # print(f'No {mm}')
            pass

    print(f'Sum: {abs(ppp).sum()}')
    pair_count = {}
    for pair in pairs:
        for x in pair:
            pair_count[x] = pair_count.get(x, 0) + 1

    max_pair_count = max(pair_count, key=pair_count.get)
    pairs_max = [pair for pair in pairs if max_pair_count in pair]

    multi = {}
    for k, v in pair_count.items():
        if v > 1:
            multi[k] = sorted([x for pair in pairs if k in pair for x in pair if x != k])
            print(k, sorted([x for pair in pairs if k in pair for x in pair if x != k]))

    def inter_id(i0, i1):
        return inter_man(pos[i0], rad[i0], pos[i1], rad[i1])

    # ID 730 has interesting properties
    for x in multi[730]:
        for y in multi[730]:
            if x < y:
                sq0, sq1 = inter_id(730, x), inter_id(730, y)
                assert is_coplanar(*sq0)
                assert is_coplanar(*sq1)
                test = inter_sq(sq0, sq1)
                if test and not is_coplanar(*sq0, *sq1):
                    a, a0, a1, m0, m1, r0, r1 = test
                    x0, x1 = sq0[0], sq1[0]
                    s0, s1 = get_segment(a, a0, a1, x0, x1)
                    print(x, y)
                else:
                    assert is_coplanar(*sq0, *sq1)
    missing_pairs = sorted({*np.argwhere(abs(pos - p_max).sum(1) > rad)[:, 0]} & pair_set)
    print(f'Missing Pair: {missing_pairs}')
    missing_cluster = sorted({*np.argwhere(abs(pos - p_max).sum(1) > rad)[:, 0]} & {*cluster})
    print(f'Missing Cluster: {missing_cluster}')
    return (abs(pos - pos_max).sum(1) <= rad_max).sum()


DATA0 = '''pos=<0,0,0>, r=4
pos=<1,0,0>, r=1
pos=<4,0,0>, r=3
pos=<0,2,0>, r=1
pos=<0,5,0>, r=3
pos=<0,0,3>, r=1
pos=<1,1,1>, r=1
pos=<1,1,2>, r=1
pos=<1,3,1>, r=1'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    # 119_330_615 too low
    # 122_517_139 too high
    main(False)
