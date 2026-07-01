def solve(data):
    x, o, visited = 0, 1, {0}
    for part in data.split(', '):
        o *= {'R': 1j, 'L': -1j}[part[0]]
        for _ in range(int(part[1:])):
            x += o
            if x in visited:
                return int(abs(x.real) + abs(x.imag))
            else:
                visited.add(x)
        # x += o * int(part[1:])
        # if x in visited:
        #     return int(abs(x.real) + abs(x.imag))
        # else:
        #     visited.add(x)
    return int(abs(x.real) + abs(x.imag))


DATA0 = '''R5, L5, R5, R3'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main() 251 too high
    main(False)
