from functools import cache
from math import prod


def f(opcode, a, b, x):
    if opcode not in ('seti', 'gtir', 'eqir'):
        a = x[a]
    if opcode[-1] == 'r':
        b = x[b]
    if opcode.startswith('add'):
        return a + b
    elif opcode.startswith('mul'):
        return a * b
    elif opcode.startswith('ban'):
        return a & b
    elif opcode.startswith('bor'):
        return a | b
    elif opcode.startswith('gt'):
        return int(a > b)
    elif opcode.startswith('eq'):
        return int(a == b)
    elif opcode.startswith('set'):
        return a
    else:
        raise ValueError


def loop0(a, x, p, y, z, _):
    assert p == 3 and x == 1
    print(f'=====> Loop 0: a={a} y={y} z={z}')
    factors = get_factors(y)

    a = 1
    # m = max(factors)
    divs = {k for k in range(1, int(y ** 0.5) + 2) if not y % k}
    divs |= {y // k for k in divs}
    for v in factors.values():
        a *= (v + 1)
    a = sum(divs)
    return a, y + 1, 12, y, y, 1  # loop 1


def loop1(a, x, p, y, z, _):
    assert p == 12
    print(f'=====> Loop 1: a={a} y={y} z={z}')
    if z > y:
        raise ValueError
    else:
        return a, 1, 3, y, z + 1, 0  # loop 0


def get_factors(n):
    factors = {}
    for k in range(2, int(n ** .5) + 2):
        while not n % k:
            n //= k
            factors[k] = factors.get(k, 0) + 1
        if n == 1:
            return factors


def solve(data):
    ((_, ip), *cmds), x = [[row.split()[0], *map(int, row.split()[1:])] for row in data.splitlines()], [0] * 6
    x[0] = 1
    # while x[ip] < len(cmds):
    # Y = 10551288
    # C = 1
    # x = [0, Y // C, 3, Y, C, 0]
    '''
    0 1 2 3 4 5
    A X P Y Z T
    
    Loop 0
    03 | T = X * Z
    04 | T = T == Y
    05 | P += T => 07 | A += Z
    06 | P += 1
    08 | X += 1
    09 | T = X > Y 
    10 | P += T => Loop 1
    11 | P = 2
    
    Loop 1
    
    12 | Z += 1
    13 | T = Z > Y
    14 | P += T
    15 | P = 1
    2  | X = 1 => Loop 0
    '''

    print('\n')
    print('Loop 0')
    for k in (3, 4, 5, 6, 8, 9, 10, 11):
        print(cmds[k])
    print('\n\n')
    print('Loop 1')
    for k in (12, 13, 14, 15, 2):
        print(cmds[k])
    print('\n\n')

    for i in range(100):
        if x[ip] > len(cmds):
            return x[0]
        if x[ip] == 3 and x[1] == 1:
            x[:] = loop0(*x)
        elif x[ip] == 12 and x[4] < x[5]:
            x[:] = loop1(*x)
        else:
            opcode, a, b, c = cmds[x[ip]]
            x[c] = f(opcode, a, b, x)
            x[ip] += 1
            print(i, x)
        # p=x[ip]
        # cmd = cmds[p]
        # opcode, a, b, c = cmd
        # x[c] = f(opcode, a, b, x)

        # print(i, p, cmd, x)
        # x[ip] += 1
    return x[0]


DATA0 = '''#ip 0
seti 5 0 1
seti 6 0 2
addi 0 1 0
addr 1 2 3
setr 1 0 0
seti 8 0 4
seti 9 0 5'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # 64 incorrect
    # print(count_factors(10551288))
