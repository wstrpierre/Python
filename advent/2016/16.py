import numpy as np

N = 272
N = 35651584


def solve(data):
    while len(data) < N:
        data += '0' + data[::-1].replace('1', 'X').replace('0', '1').replace('X', '0')[:N - len(data) - 1]
    while not len(data) % 2:
        data = ''.join(map({'00': '1', '11': '1', '01': '0', '10': '0'}.get, map(''.join, zip(data[::2], data[1::2]))))
    return data


DATA0 = '10000'

DATA = '10111011111001111'


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
