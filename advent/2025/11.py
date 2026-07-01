from functools import cache


def solve(data):
    net = {dev: tuple(out) for dev, *out in map(str.split, data.replace(':', '').splitlines())}

    @cache
    def count_paths(src='svr', inter=('dac', 'fft')):
        inter = tuple(k for k in inter if k != src)
        return int(not inter) if src == 'out' else sum(count_paths(out, inter) for out in net.get(src, []))

    return count_paths()


DATA0 = '''svr: aaa bbb
aaa: fft
fft: ccc
bbb: tty
tty: ccc
ccc: ddd eee
ddd: hub
hub: fff
eee: dac
dac: fff
fff: ggg hhh
ggg: out
hhh: out'''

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
