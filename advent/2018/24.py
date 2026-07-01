def parse_row(row):
    parts = row.split()
    n = int(parts[0])
    hp = int(parts[4])
    init = int(parts[-1])
    attack = int(parts[-6])
    attack_type = parts[-5]
    defense_parts = row.split('(')[1].split(')')[0].split('; ') if '(' in row else []
    defense = {part.split(' to ')[0]: tuple(part.split(' to ')[1].split(', ')) for part in defense_parts}
    return (init, hp, attack_type, attack, defense.get('weak', ()), defense.get('immune', ())), n


def effective_power(attacker, defender):
    attack_type, attack = attacker[2:4]
    weak, immune = defender[4:6]
    return attack * (1 + (attack_type in weak) - (attack_type in immune))


def select_targets(attackers, defenders):
    if not defenders or not attackers:
        return {}
    _, att = max((grp[3] * n, grp) for grp, n in attackers.items())
    dmg, _, tgt = max((effective_power(att, grp), grp[3] * n, grp) for grp, n in defenders.items())
    attackers = {grp: n for grp, n in attackers.items() if grp != att}
    if dmg:
        targets = {att: tgt}
        defenders = {grp: n for grp, n in defenders.items() if grp != tgt}
    else:
        targets = {}
    return targets | select_targets(attackers, defenders)


def solve(data):
    ref_armies = [dict(sorted(map(parse_row, rows.splitlines()[1:]), reverse=True)) for rows in data.split('\n\n')]
    ref_armies = [{(*grp, f'Army {i + 1} Group {j + 1}'): n for j, (grp, n) in enumerate(army.items())}
                  for i, army in enumerate(ref_armies)]

    def simul(boost=0):
        armies = [{tuple(x + boost if k == 3 and not i else x for k, x in enumerate(grp)): n
                   for grp, n in army.items()} for i, army in enumerate(ref_armies)]

        total0 = sum(sum(army.values()) for army in armies)

        for k in range(100000):
            # print(f'==========> Round {k + 1}:')
            targets = select_targets(*armies) | select_targets(*armies[::-1])

            # print(f'\t+--- Target ---+')
            for att, tgt in targets.items():
                dmg = effective_power(att, tgt)
                n = armies[0].get(att, armies[1].get(att))
                # print(f'\t{att[0]} {att[-1]} > {tgt[-1]} x {n * dmg}')

            # print(f'\t+--- Attack ---+')
            for att in sorted(targets, reverse=True):
                tgt = targets[att]
                i = 1 - (att in armies[0])
                army, enemy = armies[i], armies[1 - i]
                n = army[att]
                dmg = effective_power(att, tgt)
                loss = min(enemy[tgt], (dmg * n) // tgt[1])
                enemy[tgt] -= loss
                # print(f'\t{att[0]} {att[-1]} > {tgt[-1]} x {loss} units')

            armies = [{group: n for group, n in army.items() if n > 0} for army in armies]

            total1 = sum(sum(army.values()) for army in armies)

            if total1 < total0:
                total0 = total1
            else:
                return -1, 0

            if not all(armies):
                return int(bool(armies[1])), sum(sum(army.values()) for army in armies)
        raise StopIteration

    max_boost = 1
    min_boost = 0
    while simul(max_boost)[0]:
        min_boost = max_boost
        max_boost *= 2

    while min_boost + 1 < max_boost:
        boost0 = (min_boost + max_boost) // 2
        winner, units = simul(boost0)
        if winner:
            min_boost = boost0
        else:
            max_boost = boost0

    return simul(max_boost)[1]


DATA0 = '''Immune System:
17 units each with 5390 hit points (weak to radiation, bludgeoning) with an attack that does 4507 fire damage at initiative 2
989 units each with 1274 hit points (immune to fire; weak to bludgeoning, slashing) with an attack that does 25 slashing damage at initiative 3

Infection:
801 units each with 4706 hit points (weak to radiation) with an attack that does 116 bludgeoning damage at initiative 1
4485 units each with 2961 hit points (immune to radiation; weak to fire, cold) with an attack that does 12 slashing damage at initiative 4'''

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
