def solve(data):
    bits = {complex(*map(int, row.split(','))) for row in data.split()}
    n0, n1 = int(max(z.real for z in bits)), int(max(z.imag for z in bits))
    start, end = 0, complex(n0, n1)
    frontier, dist, visited = {start}, 0, set()
    while frontier and end not in frontier:
        dist += 1
        visited |= frontier
        frontier = {z + d for z in frontier for d in (1, -1, 1j, -1j)} - visited
        frontier = {z for z in frontier if 0 <= z.real <= n0 and 0 <= z.imag <= n1}
        frontier -= bits

    # print('\n'.join(for x in range()))
    return dist


DATA0 = '''5,4
4,2
4,5
3,0
2,1
6,3
2,4
1,5
0,6
3,3
2,6
5,1
1,2
5,5
2,5
6,5
1,4
0,4
6,4
1,1
6,1
1,0
0,5
1,6
2,0'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    main()
    # main(False)
