from pprint import pp


def solve(data):
    init, *parts = map(str.splitlines, data.split('\n\n'))
    state, n, mem, i = init[0][-2], int(init[1].split()[-2]), set(), 0
    prog = {part[0][-2]: [(p[0][-2] == '1', 2 * (p[1][-3] == 'h') - 1, p[2][-2]) for p in (part[2:], part[6:])]
            for part in parts}

    pp(prog)

    for _ in range(n):
        x, d, state = prog[state][i in mem]
        (mem.discard, mem.add)[x](i)
        i += d

    return len(mem)


DATA0 = '''Begin in state A.
Perform a diagnostic checksum after 6 steps.

In state A:
  If the current value is 0:
    - Write the value 1.
    - Move one slot to the right.
    - Continue with state B.
  If the current value is 1:
    - Write the value 0.
    - Move one slot to the left.
    - Continue with state B.

In state B:
  If the current value is 0:
    - Write the value 1.
    - Move one slot to the left.
    - Continue with state A.
  If the current value is 1:
    - Write the value 1.
    - Move one slot to the right.
    - Continue with state A.'''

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
