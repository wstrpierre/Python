from functools import cache

def solve(data):
    tree = {row.split()[0]: tuple(filter(None, row.split(')')[-1].split(', ')))
            for row in data.replace(' -> ', '').splitlines()}
    all_children = {child for children in tree.values() for child in children}
    head = ({k for k, v in tree.items() if v} - all_children).pop()

    weights = {row.split()[0]: int(row.split()[1][1:-1]) for row in data.splitlines()}

    def recurse(k=head):
        if tree[k]:
            return {f'{k}+{path}': weights[k] + w for k0 in tree[k] for path, w in recurse(k0).items()}
        else:
            return {k: weights[k]}
    @cache
    def get_weight(k):
        return weights[k] + sum(map(get_weight, tree[k]))

    # print('\n'.join(f'({w}): {k}' for k, w in recurse().items()))

    # while any(get_weight(k) != get_weight(tree[head][0]) for k in tree[head]):


    print('\n'.join(f'{k0}: {get_weight(k0)}' for k0 in tree[head]))
    return head


DATA0 = '''pbga (66)
xhth (57)
ebii (61)
havc (66)
ktlj (57)
fwft (72) -> ktlj, cntj, xhth
qoyq (66)
padx (45) -> pbga, havc, qoyq
tknk (41) -> ugml, padx, fwft
jptl (61)
ugml (68) -> gyxo, ebii, jptl
gyxo (61)
cntj (57)'''

DATA = open(__file__.removesuffix('.py') + '.txt').read()


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(DATA0 if use_test_data else DATA)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main() # 1398 too high
    main(False)
