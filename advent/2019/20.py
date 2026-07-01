import numpy as np
from scipy.ndimage import convolve
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra


def solve(data):
    rows = data.splitlines()
    width = max(map(len, rows))
    raw = np.array([[*map(ord, f'{row:<{width}}')] for row in rows])
    id_map = np.arange(raw.size).reshape(raw.shape)
    maze, gates_mask = raw == ord('.'), raw >= ord('A')
    exits = convolve(gates_mask * 10 + maze, [[0, 1, 0], [1, 1, 1], [0, 1, 0]]) == 21
    gate_ids = convolve((raw - ord('A')) * gates_mask, [[0, 1, 0], [1, 26, 1], [0, 1, 0]])[exits]
    gate_ids = np.minimum(gate_ids, gate_ids // 26 + (gate_ids % 26) * 26)
    gates = tuple(id_map[exits][gate_ids.argsort()])
    maze |= exits
    neighbors, ids, n = convolve(maze, [[0, 1, 0], [2, 0, 8], [0, 4, 0]], int)[maze], id_map[maze], len(gates)
    gen_edges = ((s, ids[neighbors & 2 ** k > 0]) for k, s in enumerate([width, 1, -width, -1]))
    edges = np.concatenate([np.stack((nb_ids, nb_ids + s)).T for s, nb_ids in gen_edges])
    dists = np.maximum(dijkstra(coo_matrix((np.ones(len(edges)), edges.T)), indices=gates)[:, gates] - 2, 0)
    dists[range(1, n - 1, 2), range(2, n, 2)] = dists[range(2, n, 2), range(1, n - 1, 2)] = 1
    return int(dijkstra(dists, indices=0)[-1])


# return int(dijkstra(coo_matrix((np.ones(len(edges)), edges.T)), indices=start)[end] - 2)


DATA0 = '''                   A               
                   A               
  #################.#############  
  #.#...#...................#.#.#  
  #.#.#.###.###.###.#########.#.#  
  #.#.#.......#...#.....#.#.#...#  
  #.#########.###.#####.#.#.###.#  
  #.............#.#.....#.......#  
  ###.###########.###.#####.#.#.#  
  #.....#        A   C    #.#.#.#  
  #######        S   P    #####.#  
  #.#...#                 #......VT
  #.#.#.#                 #.#####  
  #...#.#               YN....#.#  
  #.###.#                 #####.#  
DI....#.#                 #.....#  
  #####.#                 #.###.#  
ZZ......#               QG....#..AS
  ###.###                 #######  
JO..#.#.#                 #.....#  
  #.#.#.#                 ###.#.#  
  #...#..DI             BU....#..LF
  #####.#                 #.#####  
YN......#               VT..#....QG
  #.###.#                 #.###.#  
  #.#...#                 #.....#  
  ###.###    J L     J    #.#.###  
  #.....#    O F     P    #.#...#  
  #.###.#####.#.#####.#####.###.#  
  #...#.#.#...#.....#.....#.#...#  
  #.#####.###.###.#.#.#########.#  
  #...#.#.....#...#.#.#.#.....#.#  
  #.###.#####.###.###.#.#.#######  
  #.#.........#...#.............#  
  #########.###.###.#############  
           B   J   C               
           U   P   P               '''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)  # 658
