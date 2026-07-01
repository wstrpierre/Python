def solve(data):
    links = [[*map(int, row.split(' <-> ')[1].split(', '))] for row in data.splitlines()]
    ids = {*range(len(links))}
    groups = []

    while ids:
        x = ids.pop()
        head, visited = {x}, {x}
        while head:
            head = {j for i in head for j in links[i]} - visited
            visited |= head
        ids -= visited
        groups.append(visited)
    return len(groups)


DATA0 = '''0 <-> 2
1 <-> 1
2 <-> 0, 3, 4
3 <-> 2, 4
4 <-> 2, 3, 6
5 <-> 6
6 <-> 4, 5'''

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
