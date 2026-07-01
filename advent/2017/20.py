import numpy as np


def cross_sub(x):
    res = np.ones((x.shape[0], x.shape[0], *x.shape[1:]), int) * x
    return res - res.transpose(1, 0, *range(2, len(x.shape) + 1))


def filter_int(x):
    return x.astype(int) * (x.astype(int) == x) * (x > 0)


def solve(data):
    raw = np.array([[[int(c) for c in part[3:-1].split(',')] for part in r.split(', ')] for r in data.splitlines()])
    pos, vel, acc = raw.transpose(1, 0, 2)

    # n = 100
    # p0 = pos + n * vel + acc * n * (n + 1) // 2
    #
    # # a, b, c = acc, acc + 2 * vel, 2 * pos

    # a, b, c = map(cross_sub, (acc, acc + 2 * vel, 2 * pos))
    # delta = b ** 2 - 4 * a * c

    # x0 = (a == 0) & (b == 0) & (c == 0)
    # x1 = filter_int((a == 0) * (b != 0) * (-c / b))
    # x20, x21 = (filter_int((-b + s * delta ** 2) / (2 * a)) for s in (-1, 1))

    # for i in range(n):
    #     vel += acc
    #     pos += vel
    # raw = raw[:10]
    return

    collisions = {}
    for i, (pos0, vel0, acc0) in enumerate(raw):
        # print(i)
        for j, (pos1, vel1, acc1) in enumerate(raw):
            if i != j:
                all_sols = set()
                all_match = True
                for k in range(3):
                    acc, vel, pos = acc1[k] - acc0[k], vel1[k] - vel0[k], pos1[k] - pos0[k],
                    a, b, c = acc, acc + 2 * vel, 2 * pos
                    if a or b:
                        if a:
                            d = b ** 2 - 4 * a * c
                            if d >= 0:
                                sols = {(-b + s * d ** .5) / (2 * a) for s in (-1, 1)}
                            else:
                                sols = set()
                        else:
                            sols = {-c / b}
                        sols = {int(t) for t in sols if int(t) == t and t > 0}
                        if all_match:
                            all_sols = sols
                            all_match = False
                        else:
                            all_sols &= sols
                    elif c:
                        all_match = False
                        all_sols = set()

                if all_match:
                    raise ValueError

                if all_sols:
                    bucket = collisions.setdefault(min(all_sols), {})
                    bucket.setdefault(i, set()).add(j)
                    bucket.setdefault(j, set()).add(i)

    destroyed = set()
    collisions = dict(collisions.items())
    for t, bucket in collisions.items():
        destroyed |= {*bucket}
        for i in bucket:
            for t0, bucket0 in collisions.items():
                if t0 > t and i in bucket0:
                    for j in bucket0[i]:
                        bucket0[j].remove(i)
                    del bucket0[i]

    # return np.argmax(abs(a).sum(1))
    # return (p0 - pos).sum()

    return len(raw) - len(destroyed)


DATA0 = '''p=<-6,0,0>, v=<3,0,0>, a=<0,0,0>
p=<-4,0,0>, v=<2,0,0>, a=<0,0,0>
p=<-2,0,0>, v=<1,0,0>, a=<0,0,0>
p=<3,0,0>, v=<-1,0,0>, a=<0,0,0>'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # 150
