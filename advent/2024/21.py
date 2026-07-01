from functools import cache

N = 25


def get_net(pad_str):
    grid = {complex(i // 3, i % 3): c for i, c in enumerate(pad_str) if c != ' '}

    @cache
    def get_paths(z0, z1):
        if z0 == z1:
            return '',
        else:
            nbs = [(z0 + 1j ** k, d) for k, d in enumerate('v>^<')]
            paths = [f'{d}{p}' for z, d in nbs if abs(z1 - z0) > abs(z1 - z) and z in grid for p in get_paths(z, z1)]
            scores = [sum(c0 == c1 for c0, c1 in zip(path[:-1], path[1:])) for path in paths]
            best = max(scores)
            return tuple(path for path, score in zip(paths, scores) if score == best)

    return {f'{c0}{c1}': [*get_paths(z0, z1)] for z0, c0 in grid.items() for z1, c1 in grid.items()}


def solve(data):
    nets = tuple(map(get_net, ('789456123 0A', ' ^A<v>')))

    @cache
    def get_paths(seq, i=1):
        if len(seq) == 1:
            return '',
        else:
            paths = tuple(f'{p0}A{p1}' for p1 in get_paths(seq[1:], i) for p0 in nets[i][seq[:2]])
            min_p = min(map(len, paths))
            return tuple(path for path in paths if len(path) == min_p)

    all_paths = [get_paths(f'A{row}', 0) for row in data.split()]
    for _ in range(N):
        print(_)
        all_paths = [[p for p0 in paths for p in get_paths(f'A{p0}')] for paths in all_paths]

    # xx = ['<vA<AA>>^AvAA<^A>A<v<A>>^AvA^A<vA>^A<v<A>^A>AAvA^A<v<A>A>^AAAvA<^A>A',
    #       '<v<A>>^AAAvA^A<vA<AA>>^AvAA<^A>A<v<A>A>^AAAvA<^A>A<vA>^A<A>A',
    #       '<v<A>>^A<vA<A>>^AAvAA<^A>A<v<A>>^AAvA^A<vA>^AA<A>A<v<A>A>^AAAvA<^A>A',
    #       '<v<A>>^AA<vA<A>>^AAvAA<^A>A<vA>^A<A>A<vA>^A<A>A<v<A>A>^AAvA<^A>A',
    #       '<v<A>>^AvA^A<vA<AA>>^AAvA<^A>AAvA^A<vA>^AA<A>A<v<A>A>^AAAvA<^A>A']
    # for ppp, x in zip(all_paths, xx):
    #     print(x in ppp)
    # b = get_paths1(a[0])
    # print(paths1[0])
    # print('\n'.join(paths0[0]))
    # print('\n'.join(paths2[-1]))
    return sum([(int(pwd[:-1]) * min(map(len, paths))) for paths, pwd in zip(all_paths, data.split())])


DATA0 = '''029A
980A
179A
456A
379A'''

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
