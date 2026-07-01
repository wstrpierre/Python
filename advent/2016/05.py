from hashlib import md5

def solve(data):
    pwd = [''] * 8
    for i in range(100000000):
        h = md5(f'{data}{i}'.encode()).hexdigest()
        if h.startswith('00000'):
            if h[5] in '01234567' and not pwd[int(h[5])]:
                pwd[int(h[5])] = h[6]
            if all(pwd):
                return ''.join(pwd)

    return pwd


DATA0 = 'abc'

DATA = 'ojvtpuvg'


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
