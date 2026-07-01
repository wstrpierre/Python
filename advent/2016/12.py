def solve(data):
    prog = [[x if x.isalpha() else int(x) for x in row.split()] for row in data.splitlines()]
    i = 0
    mem = dict(zip('abcd', (0, 0, 0, 0)))
    mem['c'] = 1
    while i < len(prog):
        # for _ in range(100):
        inc = 1
        cmd, *args = prog[i]
        if i == 60:
            mem['d'] += mem['c'] + 1
            mem['c'] = 0
            print(f'{i} d+=c+1 | c=0 {mem}')
            i = 9
        # elif i == 9:
        #     mem['d'] += mem['c'] + 1
        #     mem['d'] = 0
        #     print(f'{i} d+=c | c=0 {mem}')
        #     i = 16
        elif i == 100:
            mem['a'] += mem['b'] + 1
            mem['b'] = 0
            print(f'{i} a+=b+1 | b=0 {mem}')
            i = 13
        else:
            print(i, cmd, *args, mem)
            if cmd == 'cpy':
                mem[args[1]] = mem.get(args[0], args[0])
            elif cmd == 'inc':
                mem[args[0]] += 1
            elif cmd == 'dec':
                mem[args[0]] -= 1
            elif cmd == 'jnz':
                if mem.get(args[0], args[0]):
                    inc = mem.get(args[1], args[1])
            else:
                raise RuntimeError('unknown command')
            i += inc
    return mem['a']


DATA0 = '''cpy 41 a
inc a
inc a
dec a
jnz a 2
dec a'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # 29860969 too high
