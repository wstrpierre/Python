def cycle(a):
    b = a % 8  # 2,4
    b ^= 2  # 1,2 max 5
    c = a // 2 ** b  # 7,5 max 32
    b ^= 7  # 1,7
    b ^= c  # 4,1
    return b % 8  # 5,5


def solve_1(data):
    register = [int(row.split(': ')[1]) for row in data.split('\n\n')[0].splitlines()]
    prog = tuple(map(int, data.split('\n\n')[1].split(': ')[1].split(',')))

    i = 0
    out = []
    while i < len(prog):
        opcode, p = prog[i: i + 2]
        print(opcode, p)
        i += 2
        x = register[p - 4] if 4 <= p < 7 else p

        if opcode == 0:
            register[0] //= 2 ** x
        elif opcode == 1:
            register[1] ^= p
        elif opcode == 2:
            register[1] = x % 8
        elif opcode == 3:
            if register[0]:
                i = p
        elif opcode == 4:
            register[1] ^= register[2]
        elif opcode == 5:
            out.append(x % 8)
        elif opcode == 6:
            register[1] = register[0] // 2 ** x
        elif opcode == 7:
            register[2] = register[0] // 2 ** x
    return ','.join(map(str, out))


def solve(data):
    prog = tuple(map(int, data.split('\n\n')[1].split(': ')[1].split(',')))
    a = 27334280
    out = []
    out_map = {}
    S = 8
    # res = [x for x in range(8 * S) if cycle(x) == prog[0]]
    # res = [x + 256 * y for x in res for y in range(8) if cycle(x // 8 + 32 * y) == prog[1]]
    # res = [x + 2048 * y for x in res for y in range(8) if cycle(x // 64 + 32 * y) == prog[2]]
    res=[x for x in range(8) if cycle(x) == prog[-1]]

    for i, p in enumerate(prog[-2::-1], 1):
        res = [x*8 + y for x in res for y in range(8) if cycle(x*8 + y ) == p]
        print(i, res)
    # a = res[3]
    a = 190615597431823
    while a:
        out.append(cycle(a))
        a //= 8
    return min(res)


DATA0 = '''Register A: 729
Register B: 0
Register C: 0

Program: 0,1,5,4,3,0'''

DATA = '''Register A: 27334280
Register B: 0
Register C: 0

Program: 2,4,1,2,7,5,0,3,1,7,4,1,5,5,3,0'''


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    main()
    # main(False)  # 7,6,5,3,6,5,7,0,4
