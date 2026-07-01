def solve(data):
    tube = {complex(i, j): c for i, row in enumerate(data.splitlines()) for j, c in enumerate(row) if c != ' '}
    p, p0, o, w, res = [*tube][0], 0, 1, '', 0
    while x := tube.get(p):
        res += 1
        if x == '+':
            o *= 1j if (p + o * 1j) in tube else -1j
        if x.isalpha():
            w += x
        p += o

    return w, res


DATA0 = '''     |          
     |  +--+    
     A  |  C    
 F---|----E|--+ 
     |  |  |  D 
     +B-+  +--+ 
'''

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
