def solve(data):
    raw = [sorted(tuple(map(int, r.split())) for r in p.split(':')[-1].splitlines() if r) for p in data.split('\n\n')]
    seeds, maps = sorted(zip(raw[0][0][::2], raw[0][0][1::2])), raw[1:]

    def transform(seq, m):
        if seq:
            if m:
                ((x, h), *seq), ((x0, y0, h0), *m) = seq, m
                if x < x0:
                    if x0 > x + h:
                        return [(x, h), *transform(seq, [(x0, y0, h0), *m])]
                    else:
                        raise ValueError
                        # return [(x, x + h - x0), *transform(seq, m)]
                else:
                    if x + h > x0 + h0:
                        return transform([(x, h), *seq], m)
                    else:
                        raise ValueError
            else:
                return seq
        else:
            return []

        pass

    o = transform(seeds, maps[0])
    print(o)
    return 0


DATA0 = '''seeds: 79 14 55 13

seed-to-soil map:
50 98 2
52 50 48

soil-to-fertilizer map:
0 15 37
37 52 2
39 0 15

fertilizer-to-water map:
49 53 8
0 11 42
42 0 7
57 7 4

water-to-light map:
88 18 7
18 25 70

light-to-temperature map:
45 77 23.txt
81 45 19
68 64 13

temperature-to-humidity map:
0 69 1
1 0 69

humidity-to-location map:
60 56 37
56 93 4'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    main()
    # main(False)
