def solve(data):
    cmds = [[row.split()[0], [c if c.isalpha() else int(c) for c in row.split()[1:]]] for row in data.splitlines()]
    mem = {c: (c == 'a') * 7 for c in 'abcd'}
    i = 0
    limit = 1000
    while i < len(cmds):
        if not limit:
            print('Limit reached')
            return 0
        else:
            limit -= 1


        cmd, args = cmds[i]
        print(i, cmd, args)

        if i == 7:
            assert cmds[5][0] == 'inc'
            assert cmds[6][0] == 'dec'
            assert cmds[7][0] == 'jnz'
            print('==> a += c')
            mem['a'] += mem['c']
            mem['c'] = 0

        if i == 9:
            assert cmds[4][0] == 'cpy'
            assert cmds[5][0] == 'inc'
            assert cmds[6][0] == 'dec'
            assert cmds[7][0] == 'jnz'
            assert cmds[8][0] == 'dec'
            assert cmds[9][0] == 'jnz'
            print('==> a += b * d')
            mem['a'] += mem['b'] * mem['d']
            mem['d'] = 0

        if i == 15:
            assert cmds[13][0] == 'dec'
            assert cmds[14][0] == 'inc'
            assert cmds[15][0] == 'jnz'
            print('==> c += d')
            mem['c'] += mem['d']
            mem['d'] = 0

        # if i == 18:
        #     assert cmds[2][0] == 'cpy'
        #     assert cmds[3][0] == 'cpy'
        #     assert cmds[4][0] == 'cpy'
        #     assert cmds[5][0] == 'inc'
        #     assert cmds[6][0] == 'dec'
        #     assert cmds[7][0] == 'jnz'
        #     assert cmds[8][0] == 'dec'
        #     assert cmds[9][0] == 'jnz'
        #     assert cmds[10][0] == 'dec'
        #     assert cmds[11][0] == 'cpy'
        #     assert cmds[12][0] == 'cpy'
        #     assert cmds[13][0] == 'dec'
        #     assert cmds[14][0] == 'inc'
        #     assert cmds[15][0] == 'jnz'
        #     assert cmds[16][0] == 'tgl'
        #     assert cmds[17][0] == 'cpy'
        #     assert cmds[18][0] == 'jnz'
        #     mem['c'] += mem['d']
        #     mem['d'] = 0

        if cmd == 'cpy':
            x, y = args
            assert y in mem
            mem[y] = mem.get(x, x)
        elif cmd == 'inc':
            if args[0] in mem:
                mem[args[0]] += 1
        elif cmd == 'dec':
            if args[0] in mem:
                mem[args[0]] -= 1
        elif cmd == 'jnz':
            x, y = args
            i += (mem.get(x, x) != 0) * (mem.get(y, y) - 1)
        elif cmd == 'tgl':
            j = i + mem.get(args[0], args[0])
            print(f'==> Toggling {j}')
            if 0 <= j < len(cmds):
                tgt = cmds[j]
                if len(tgt[1]) == 1:
                    tgt[0] = 'dec' if tgt[0] == 'inc' else 'inc'
                elif len(tgt[1]) == 2:
                    tgt[0] = 'jnz' if tgt[0] == 'cpy' else 'jnz'
                else:
                    raise ValueError(f'Invalid args: {tgt}')
        else:
            raise ValueError(f'Unknown command: {cmd}')
        i += 1

    return mem['a']


DATA0 = '''cpy 2 a
tgl a
tgl a
tgl a
cpy 1 a
dec a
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
    main(False)
