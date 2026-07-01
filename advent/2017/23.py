def solve_(data):
    register = {k: int(k == 'a') for k in 'abcdefgh'}
    a = 1
    # register = {k: 0 for k in 'abcdefgh'}
    prog = [(row.split()[0], *(x if x in register else int(x) for x in row.split()[1:])) for row in data.splitlines()]
    i = 0
    res = 0
    for _ in range(100):
        if i == 11:
            print(f'{i:02} | f &= b % d')
            assert register['d'] > 1
            assert 0 < register['e'] < register['b']
            register['g'] = 0
            register['e'] = register['b']
            register['f'] &= bool(register['b'] % register['d'])
            i = 20
        elif i == 10:
            register['f'] &= bool(register['b'] % register['d'])
            register['d'] += 1
            if register['b'] == register['d']:
                pass

        else:
            cmd, x, y = prog[i]
            print(f'{i:02} | {cmd} {x} ({register.get(x, x)}) {y} ({register.get(y, y)})')
            y = register.get(y, y)
            inc = 1
            if cmd == 'set':
                register[x] = y
            elif cmd == 'sub':
                register[x] -= y
            elif cmd == 'mul':
                register[x] *= y
                res += 1
            elif cmd == 'jnz':
                if register.get(x, x):
                    inc = y
            else:
                raise ValueError
            i += inc
    return res


def find_primes(n):
    pass


def is_not_prime(x):
    for q in range(2, int(x ** .5) + 2):
        if not x % q:
            return True
    return False


B = 108_100


def solve(data):
    primes = []
    for x in range(2, int((108_100 + 17 * 1000) ** .5) + 1):
        is_pr

    return sum(map(is_not_prime, range(108_100, 125_100 + 17, 17)))


DATA0 = ''''''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # 908
