import numpy as np

N = 1_000_000_000


def shuffle(seq, data):
    for cmd in data.split(','):
        if cmd[0] == 's':
            x = int(cmd[1:])
            seq[:] = seq[-x:] + seq[:-x]
        else:
            if cmd[0] == 'x':
                x, y = map(int, cmd[1:].split('/'))
            else:
                x, y = map(seq.index, cmd[1:].split('/'))
            seq[x], seq[y] = seq[y], seq[x]


def solve(data):
    seq, x0, flip = [*range(16)], np.array([*range(16)]), ''.join(chr(i + 97) for i in range(16))
    for cmd in data.split(','):
        if cmd[0] == 's':
            x = int(cmd[1:])
            seq[:] = seq[-x:] + seq[:-x]
        if cmd[0] == 'x':
            x, y = map(int, cmd[1:].split('/'))
            seq[x], seq[y] = seq[y], seq[x]
        if cmd[0] == 'p':
            a, b = cmd[1:].split('/')
            flip = flip.replace(a, '#').replace(b, a).replace('#', b)

    m0 = np.array([[j == i for j in range(16)] for i in seq], int)

    f0 = np.array([[97 + j == i for j in range(16)] for i in map(ord, flip)], int)

    m = np.linalg.matrix_power(m0, N)
    f = np.argwhere(np.linalg.matrix_power(f0, N))[:, 1]

    final = [*map(f.__getitem__, m @ x0)]
    seq = [chr(i + 97) for i in range(16)]
    shuffle(seq, data)
    shuffle(seq, data)
    shuffle(seq, data)
    print(''.join(seq))

    print(''.join(chr(97 + x) for x in final))
    return ''.join(chr(97 + x) for x in final)


DATA0 = '''s1,x3/4,pe/b'''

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
