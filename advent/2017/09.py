def solve(data):
    valid, skip, score, depth = True, False, 0, 0
    txt =''
    for c in data:
        if skip:
            skip = False
        elif c == '!':
            skip = True
        elif valid and c == '<':
            valid = False
        elif not valid and c == '>':
            valid = True
        else:
            if valid:
                txt +=c
                if c == '{':
                    depth += 1
                if c == '}':
                    # score += depth
                    depth -= 1
            else:
                score +=1
    print(txt)
    return score

DATA0 = '''{{<!!>},{<!!>},{<!!>},{<!!>}}'''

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
