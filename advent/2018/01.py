def solve(data):
    freqs, freq = {0}, 0

    for i in range(1000):
        for x in map(int, data.split()):
            freq += x
            if freq in freqs:
                return freq
            else:
                freqs.add(freq)

    return sum(map(int, data.split()))


DATA0 = ''''''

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
