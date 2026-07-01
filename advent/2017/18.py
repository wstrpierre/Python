def solve(data):
    mems = [{'p': p} for p in (0, 1)]
    cmds = [(c, x if x.isalpha() else int(x), (y[0] if y[0].isalpha() else int(y[0])) if y else 0)
            for c, x, *y in map(str.split, data.splitlines())]

    cursors = [0, 0]
    queues = [], []
    wait = [False, False]
    res = 0
    for _ in range(1000000):
        for k in (0, 1):
            if not wait[k]:
                mem = mems[k]
                i = cursors[k]
                cmd, x, y = cmds[i]
                msg = f'{k} => {i:02}:\t'
                str_x = f'{x}({mem.get(x, 0)})' if isinstance(x, str) else f'{x}'
                str_y = f'{y}({mem.get(y, 0)})' if isinstance(y, str) else f'{y}'

                if cmd == 'rcv':
                    print(msg + f'{cmd} {str_x}')
                elif cmd == 'snd':
                    print(msg + f'{cmd} {str_x}')
                elif cmd == 'set':
                    print(msg + f'{str_x} = {str_y}')
                elif cmd == 'add':
                    print(msg + f'{str_x} += {str_y}')
                elif cmd == 'mul':
                    print(msg + f'{str_x} *= {str_y}')
                elif cmd == 'mod':
                    print(msg + f'{str_x} %= {str_y}')
                elif cmd == 'jgz':
                    print(msg + f'{str_x} ++ {str_y}')
                else:
                    raise KeyError(cmd)

                y = mem.get(y, 0) if isinstance(y, str) else y
                inc = 1
                if cmd == 'rcv':
                    if queues[k]:
                        mem[x] = queues[k].pop(0)
                        print(mem[x])
                    else:
                        inc = 0
                        wait[k] = True
                        if wait[1 - k]:
                            return res
                elif cmd == 'snd':
                    res += k
                    x = mem.get(x, 0) if isinstance(x, str) else x
                    queues[1 - k].append(x)
                    wait[1 - k] = False
                    print(queues[1 - k])
                elif cmd == 'set':
                    mem[x] = y
                elif cmd == 'add':
                    mem[x] = mem.get(x, 0) + y
                elif cmd == 'mul':
                    mem[x] = mem.get(x, 0) * y
                elif cmd == 'mod':
                    mem[x] = mem.get(x, 0) % y
                elif cmd == 'jgz':
                    x = mem.get(x, 0) if isinstance(x, str) else x
                    if x > 0:
                        inc = y
                else:
                    raise KeyError(cmd)
                i += inc
                cursors[k] = i
    raise StopIteration


DATA0 = '''snd 1
snd 2
snd p
rcv a
rcv b
rcv c
rcv d'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # 14986 too high
