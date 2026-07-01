def is_valid(room):
    nm, sid, check = room[:-1].replace('[', '-').rsplit('-', 2)
    return (''.join([*zip(*sorted((-nm.count(x), x) for x in {*nm.replace('-', '')})[:5])][1]) == check) * int(sid)


def parse(room):
    nm, sid, _ = room.replace('[', '-').rsplit('-', 2)
    shift = int(sid)
    chars = [[chr((ord(c) - 97 + shift) % 26 + 97) for c in w] for w in nm.split('-')]
    return ' '.join(''.join(w) for w in chars)


def solve(data):
    # return sum(map(is_valid, data.splitlines()))
    for row in data.splitlines():
        if is_valid(row):
            print(is_valid(row), parse(row))


DATA0 = '''qzmt-zixmtkozy-ivhz-343['''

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
