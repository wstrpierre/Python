from hashlib import md5
import re


def solve(data):
    r3 = re.compile(r'(.)\1{2}')
    r5 = re.compile(r'(.)\1{4}')

    res3 = {}
    res5 = {}
    for i in range(100000):
        print(i)
        h = f'{data}{i}'
        for _ in range(2017):
            h = md5(h.encode()).hexdigest().lower()
        s3 = r3.findall(h)
        if s3:
            res3[i] = s3[0]
        s5 = r5.findall(h)
        if s5:
            res5[i] = s5[0]

    valid_ids = set()
    for k, v in res5.items():
        for c in v:
            for i in range(max(0, k - 1000), k):
                if c in res3.get(i, []):
                    valid_ids.add(i)
    # for k, v in res3.items():
    #     for c in v:
    #         for i, v0 in
    #         for i in range(k + 1, k + 1001):
    #             if c in res5.get(i, []):
    #                 valid_ids.add(i)
    return sorted(valid_ids)[63]
    return 0


DATA0 = 'abc'

DATA = 'ihaygndm'


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
