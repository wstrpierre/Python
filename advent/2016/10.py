def solve(data):
    tree, buckets = {}, {}
    for row in data.splitlines():
        print(row)
        parts = row.split()
        if parts[0] == 'bot':
            tree[f'B{parts[1]}'] = f'{parts[5][0].upper()}{parts[6]}', f'{parts[-2][0].upper()}{parts[-1]}'
        else:
            buckets.setdefault(f'B{parts[-1]}', []).append(int(parts[1]))

    pending = [k for k, bucket in buckets.items() if k[0] == 'B' and len(bucket) == 2]
    while pending:
        k = pending.pop()
        for k0, v0 in zip(tree[k], sorted(buckets[k])):
            buckets.setdefault(k0, []).append(v0)
            assert len(buckets[k0]) <= 2
            if k0[0] == 'B' and len(buckets[k0]) == 2:
                # if {*buckets[k0]} == {17, 61}:
                #     return int(k0[1:])
                pending.append(k0)
        del buckets[k]
    return buckets['O0'][0] * buckets['O1'][0] * buckets['O2'][0]


DATA0 = '''value 5 goes to bot 2
bot 2 gives low to bot 1 and high to bot 0
value 3 goes to bot 1
bot 1 gives low to output 1 and high to bot 0
bot 0 gives low to output 2 and high to output 0
value 2 goes to bot 2'''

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
