def rank_wins(runs):
    """Stable insertion sort, ascending active play time."""
    wins = []
    for run in runs:
        if run['outcome'] != 'won':
            continue
        wins.append(run)
        i = len(wins)-1
        while i > 0 and wins[i-1]['seconds'] > run['seconds']:
            wins[i] = wins[i-1]
            i -= 1
        wins[i] = run
    return wins
