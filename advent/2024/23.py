import numpy as np
from itertools import combinations
from functools import cache

def solve(data):
    links = {n: set() for r in data.split() for n in r.split('-')}
    for n0, n1 in (r.split('-') for r in data.split()):
        links[n0].add(n1)
        links[n1].add(n0)

    @cache
    def cluster(grp):
        inter = set.intersection(*(links[n] for n in grp)) - {*grp}
        return max([*(cluster(tuple(sorted({*grp, n}))) for n in inter), grp], key=len)

    lans = set()
    for n0, nbs in links.items():
        if n0[0] == 't':
            for n1 in nbs:
                for n2 in nbs & links[n1]:
                    lans.add(tuple(sorted((n0, n1, n2))))
    # lans = sorted(lans)
    # print(lans)
    return ','.join(max([cluster((n,)) for n in links], key=len))
    # return len(lans)


DATA0 = '''kh-tc
qp-kh
de-cg
ka-co
yn-aq
qp-ub
cg-tb
vc-aq
tb-ka
wh-tc
yn-cg
kh-ub
ta-co
de-co
tc-td
tb-wq
wh-td
ta-ka
td-qp
aq-cg
wq-ub
ub-vc
de-ta
wq-aq
wq-vc
wh-yn
ka-de
kh-ta
co-tc
wh-qp
tb-vc
td-yn'''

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
