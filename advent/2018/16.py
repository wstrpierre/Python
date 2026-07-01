def f(opcode, a, b, x):


    if opcode in (3, 9):
        return a + b
    elif opcode in (4, 10):
        return a * b
    elif opcode in (5, 11):
        return a & b
    elif opcode in (6, 12):
        return a | b
    elif opcode in (7, 13, 1):
        return a > b
    elif opcode in (8, 14, 2):
        return a == b
    else:
        return a


def solve(data):
    parts = data.split('\n\n\n\n')
    gen = (part.splitlines() for part in parts[0].split('\n\n'))
    gen = ([rows[1].split()] + [r.split('[')[1][:-1].split(', ') for r in rows[::2]] for rows in gen)
    samples = [tuple(tuple(map(int, r)) for r in part) for part in gen]
    prog = [[*map(int, row.split())] for row in parts[1].splitlines()]

    op_map = {i: {*range(16)} for i in range(16)}

    for op, x, y in samples:
        op_map[op[0]] &= {opcode for opcode in range(16) if f(opcode, *op[1:3], x) == y[op[3]]}

    def check(op, x, y):
        return sum(f(opcode, *op[1:3], x) == y[op[3]] for opcode in range(16))

    ops = [-1] * 16
    while op_map:
        x = next(i for i, opcodes in op_map.items() if len(opcodes) == 1)
        y = op_map.pop(x).pop()
        ops[x] = y
        op_map = {i: opcodes - {y} for i, opcodes in op_map.items()}

    x = [0, 0, 0, 0]
    for op in prog:
        x[op[3]] = f(ops[op[0]], *op[1:3], x)
    return x[0]


DATA0 = '''Before: [3, 2, 1, 1]
9 2 1 2
After:  [3, 2, 2, 1]'''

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
