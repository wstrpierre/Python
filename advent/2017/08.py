def solve(data):
    mem, m = {row.split()[0]: 0 for row in data.splitlines()}, 0
    for row in data.splitlines():
        p, sgn, d, _, q, op, x = row.split()
        if op == '>':
            cond = mem[q] > int(x)
        elif op == '<':
            cond = mem[q] < int(x)
        elif op == '>=':
            cond = mem[q] >= int(x)
        elif op == '<=':
            cond = mem[q] <= int(x)
        elif op == '==':
            cond = mem[q] == int(x)
        elif op == '!=':
            cond = mem[q] != int(x)
        else:
            raise ValueError(op)
        if cond:
            mem[p] += (-1, 1)[sgn == 'inc'] * int(d)
        m = max([m, *mem.values()])
    return m


DATA0 = '''b inc 5 if a > 1
a inc 1 if b < 5
c dec -10 if a >= 1
c inc -20 if c == 10'''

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
