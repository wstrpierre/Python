def solve(data):
    seq, n = [*map(ord, data), 17, 31, 73, 47, 23], 256
    mem, skip, i = [*range(n)], 0, 0
    for _ in range(64):
        for x in seq:
            mem[:x] = mem[:x][::-1]
            mem = mem[(skip + x) % n:] + mem[:(skip + x) % n]
            i += skip + x
            skip += 1
    mem = mem[-i % n:] + mem[:-i % n]
    res = ''
    for i in range(16):
        h = 0
        for x in mem[16 * i:16 * (i + 1)]:
            h ^= x
        res += format(h,'02x')
    return res


DATA0 = ''

DATA = '102,255,99,252,200,24,219,57,103,2,226,254,1,0,69,216'


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # 6480 too high
