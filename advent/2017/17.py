N = 50_000_000


def solve(d):
    x,n,i = 0,1,0
    while n < N:
        x = x if i else n
        k = (n - i - 1) // d + 1
        n += k
        i = (i + k * (d + 1)) % n
    return x


DATA0 = 3

DATA = 314


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main() # 1222153  too low
    main(False)
