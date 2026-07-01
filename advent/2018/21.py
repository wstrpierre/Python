def f(opcode, a, b, x):
    if opcode not in ('seti', 'gtir', 'eqir'):
        a = x[a]
    if opcode != 'setr' and opcode[-1] == 'r':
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


def solve(data):
    prev=0
    buffer = set()

    ((_, ip), *cmds), x = [[row.split()[0], *map(int, row.split()[1:])] for row in data.splitlines()], [0] * 6

    def get_str_var(k):
        return '#' if k == ip else f'{chr(65 + k)}({x[k]})'

    for i in range(0x_1000000):
        if x[ip] >= len(cmds):
            return i
        p = x[ip]
        cmd = cmds[p]
        opcode, a, b, c = cmd

        var_a = str(a) if opcode in ('seti', 'gtir', 'eqir') else get_str_var(a)
        var_b = get_str_var(b) if opcode != 'setr' and opcode[-1] == 'r' else str(b)
        var_c = get_str_var(c)

        if opcode.startswith('add'):
            op = '+'
        elif opcode.startswith('mul'):
            op = '*'
        elif opcode.startswith('ban'):
            op = '&'
        elif opcode.startswith('bor'):
            op = '|'
        elif opcode.startswith('gt'):
            op = '>'
        elif opcode.startswith('eq'):
            op = '=='
        elif opcode.startswith('set'):
            op = ''
        else:
            raise ValueError

        msg = f'{var_c} = {var_a} {op} {var_b}' if op else f'{var_c} = {var_a}'
        if op in '+*&|':
            if var_b == var_c:
                var_a, var_b = var_b, var_a
            if var_a == var_c:
                msg = f'{var_c} {op}= {var_b}'

        if p == 28:
            if x[3] in buffer:
                return prev
            else:
                buffer.add(x[3])
                prev = x[3]
            print(f'{x[3]:x}')

            # x[3]=x[0]
        if p == 18 and (x[4] + 1) * 256 <= x[1]:
            # print(f'{i:04} > {p:02}: E({x[4]}) = B({x[1]}) // 256')
            # print(f'{i:04} > {p:02}: C({x[2]}) = 1')
            x[4] = x[1] >> 8
            x[2] = 1
            x[ip] = 23
        else:
            # print(f'{i:04} | {p:02}: {msg}')
            x[c] = f(opcode, a, b, x)
            x[ip] += 1



    print('Limit reached.')
    raise ValueError


'''
18: B >>= 8
09: D += B & 0xff
10: D %= 0x1000000
11: D *= 0x1016b
12: D %= 0x1000000
14: if B < 0x100 => Out


while B <= 256:
    

'''

'''
08: E = B % 0x_100
09: D(5157019) += E(1)
10: D(5157020) %= 0x_1000000
11: D(5157020) *= 0x_1016b
12: D(339842460980) %= 0x_1000000
13: E = 0x_100 > B(1)
14: # += E(1)

If False
18: E = B // 256
18: C = 1
26: B = E


If True
28: E = D == A
29: If E => Out
06: B = D | 65536
07: D = 14906355
'''

DATA = '''#ip 5
seti 123 0 3
bani 3 456 3
eqri 3 72 3
addr 3 5 5
seti 0 0 5
seti 0 9 3
bori 3 65536 1
seti 14906355 8 3
bani 1 255 4
addr 3 4 3
bani 3 16777215 3
muli 3 65899 3
bani 3 16777215 3
gtir 256 1 4
addr 4 5 5
addi 5 1 5
seti 27 8 5
seti 0 4 4
addi 4 1 2
muli 2 256 2
gtrr 2 1 2
addr 2 5 5
addi 5 1 5
seti 25 1 5
addi 4 1 4
seti 17 2 5
setr 4 9 1
seti 7 0 5
eqrr 3 0 4
addr 4 5 5
seti 5 3 5'''


def main():
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main()
