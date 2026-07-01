def solve(data):
    return 0


DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main():
    from time import time_ns
    t0 = time_ns()
    solution = DATA
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    main()
    # main(False)
