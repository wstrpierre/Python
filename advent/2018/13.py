def solve(n):
    i, j, seq = 0, 1, [3, 7]
    tgt = [*map(int, str(n))]

    for k in range(1000000):
        for _ in range(1000):
            for x in map(int, str(seq[i] + seq[j])):
                seq.append(x)
                if seq[-len(tgt):] == tgt:
                    print(seq)
                    return len(seq) - len(tgt)
            i, j = (i + seq[i] + 1) % len(seq), (j + seq[j] + 1) % len(seq)
        print(f'Batch {k + 1} done.')
    return 0


N0 = 59414

N = 286051


def main(use_test_data=True):
    from time import time_ns
    t0 = time_ns()
    solution = solve(N0 if use_test_data else N)
    calc_time = (time_ns() - t0) / 1e6
    print(f'Solution ====> {solution} | Calc time = {calc_time:.0f} ms.')


if __name__ == '__main__':
    # main()
    main(False)
