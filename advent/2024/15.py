import numpy as np

ORIENTS = (1, 0), (0, 1), (-1, 0), (0, -1)


def add(p0, p1): return p0[0] + p1[0], p0[1] + p1[1]


def solve(data):
    data = data.replace('O', '[]').replace('#', '##').replace('.', '..').replace('@', '@.')
    raw_grid, raw_seq = data.split('\n\n')
    seq = [ORIENTS['v>^<'.index(c)] for c in raw_seq.replace('\n', '')]
    grid = np.array([*map(tuple, raw_grid.splitlines())], 'U1')
    cur = tuple(np.argwhere(grid == '@')[0])

    # print('\n'.join(''.join(row) for row in grid))
    for d in seq:

        # print('\n'.join(''.join(row) for row in grid))
        grp = [cur]
        tgt = add(cur, d)

        # print(grid[tgt])

        if d[0]:
            head = {tgt, add(tgt, {'[': (0, 1), ']': (0, -1), '.': (0, 0), '#': (0, 0)}[grid[tgt]])}
        else:
            head = {tgt}
        head = {p for p in head if grid[p] != '.'}

        while head and all(grid[p] in '[]' for p in head):
            grp += [*head]
            head = {add(p, d) for p in head}
            head = {p for p in head if grid[p] != '.'}
            if d[0]:
                head = {add(p, {'[': (0, 1), ']': (0, -1), '#': (0, 0)}[grid[p]]) for p in head} | head

        if not head:
            cur = tgt
            for p in grp[::-1]:
                grid[add(p, d)] = grid[p]
                grid[p] = '.'

    # print('\n'.join(''.join(row) for row in grid))
    return sum(100 * x + y for x, y in np.argwhere(grid == '['))


DATA0 = '''##########
#..O..O.O#
#......O.#
#.OO..O.O#
#..O@..O.#
#O#..O...#
#O..O..O.#
#.OO.O.OO#
#....O...#
##########

<vv>^<v^>v>^vv^v>v<>v^v<v<^vv<<<^><<><>>v<vvv<>^v^>^<<<><<v<<<v^vv^v>^
vvv<<^>^v^^><<>>><>^<<><^vv^^<>vvv<>><^^v>^>vv<>v<<<<v<^v>^<^^>>>^<v<v
><>vv>v^v^<>><>>>><^^>vv>v<^^^>>v^v^<^^>v^^>v^<^v>v<>>v^v^<v>v^^<^^vv<
<<v<^>>^^^^>>>v^<>vvv^><v<<<>^^^vv^<vvv>^>v<^^^^v<>^>vvvv><>>v^<<^^^^^
^><^><>>><>^^<<^^v>>><^<v>^<vv>>v>>>^v><>^v><<<<v>>v<v<v>vvv>^<><<>^><
^>><>^v<><^vvv<^^<><v<<<<<><^v<<<><<<^^<v<^^^><^>>^<v^><<<^>>^v<v^v<v^
>^>>^v>vv>^<<^v<>><<><<v<<v><>v<^vv<<<>^^v^>^^>>><<^v>>v^v><^^>>^<>vv^
<><^^>^^^<><vvvvv^v<v<<>^v<v>v<<^><<><<><<<^^<<<^<<>><<><^^^>^^<>^>v<>
^^>vv<^v^v<vv>^<><v<^v>^^^>>>^^vvv^>vvv<>>>^<^>>>>>^<<^v>^vvv<>^<><<v>
v^^>>><<^^<>>^v^<v^vv<>v^<<>^<^v^v><^<<<><<^<v><v<>vv>>v><v^<vv<>v^<<^'''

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
