def solve1(data):
    seq = 'decab'
    for row in data.splitlines():
        parts = row.split()
        if parts[0] == 'swap':
            if parts[1] == 'position':
                i, j = sorted(map(int, (parts[2], parts[5])))
                seq = seq[:i] + seq[j] + seq[i + 1:j] + seq[i] + seq[j + 1:]
            elif parts[1] == 'letter':
                a, b = parts[2], parts[5]
                seq = seq.replace(a, '@').replace(b, a).replace('@', b)
            else:
                raise ValueError(f'Unknown: {parts[1]}')
        elif parts[0] == 'rotate':
            if parts[1] == 'based':
                a = parts[-1]
                i = seq.index(a) + 1
                i += i > 4
                i %= len(seq)
            else:
                i = int(parts[2])
            if parts[1] == 'left':
                seq = seq[i:] + seq[:i]
            elif parts[1] in ('right', 'based'):
                seq = seq[-i:] + seq[:-i]
            else:
                raise ValueError(f'Unknown: {parts[1]}')
        elif parts[0] == 'reverse':
            i, j = int(parts[2]), int(parts[4])
            seq = seq[:i] + seq[i: j + 1][::-1] + seq[j + 1:]
        elif parts[0] == 'move':
            i, j = int(parts[2]), int(parts[5])
            a, seq = seq[i], seq[:i] + seq[i + 1:]
            seq = seq[:j] + a + seq[j:]
        else:
            raise ValueError(f'Unknown: {parts[0]}')
        print(row)
        print(seq)
    return seq


def solve2(data):
    seq = 'fbgdceah'
    for row in data.splitlines()[::-1]:
        parts = row.split()
        if parts[0] == 'swap':
            if parts[1] == 'position':
                i, j = sorted(map(int, (parts[2], parts[5])))
                seq = seq[:i] + seq[j] + seq[i + 1:j] + seq[i] + seq[j + 1:]
            elif parts[1] == 'letter':
                a, b = parts[2], parts[5]
                seq = seq.replace(a, '@').replace(b, a).replace('@', b)
            else:
                raise ValueError(f'Unknown: {parts[1]}')
        elif parts[0] == 'rotate':
            if parts[1] == 'based':
                a = parts[-1]
                i = seq.index(a) - 1
                if (i + len(seq)) % 2 or i<0:
                    i -= 1
                    while i < 8:
                        i += len(seq)
                i //= 2
                i += 1 + (i > 3)
                i %= len(seq)


            else:
                i = int(parts[2])
            if parts[1] == 'left':
                seq = seq[-i:] + seq[:-i]
            elif parts[1] in ('right', 'based'):
                seq = seq[i:] + seq[:i]
            else:
                raise ValueError(f'Unknown: {parts[1]}')
        elif parts[0] == 'reverse':
            i, j = int(parts[2]), int(parts[4])
            seq = seq[:i] + seq[i: j + 1][::-1] + seq[j + 1:]
        elif parts[0] == 'move':
            j, i = int(parts[2]), int(parts[5])
            a, seq = seq[i], seq[:i] + seq[i + 1:]
            seq = seq[:j] + a + seq[j:]
        else:
            raise ValueError(f'Unknown: {parts[0]}')
        print(row)
        print(seq)
    return seq


solve = solve2

DATA0 = '''swap position 4 with position 0
swap letter d with letter b
reverse positions 0 through 4
rotate left 1 step
move position 1 to position 4
move position 3 to position 0
rotate based on position of letter b
rotate based on position of letter d'''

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
