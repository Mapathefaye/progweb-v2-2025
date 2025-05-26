def simulate_digestion(sequence: str, pattern: str) -> list[int]:
    """Retourne les longueurs des fragments après digestion"""
    sequence = sequence.upper()
    pattern = pattern.upper()

    cut_sites = []
    i = 0
    while i <= len(sequence) - len(pattern):
        if sequence[i:i+len(pattern)] == pattern:
            cut_sites.append(i)
        i += 1

    if not cut_sites:
        return [len(sequence)]

    fragments = []
    previous = 0
    for pos in cut_sites:
        fragments.append(pos - previous)
        previous = pos
    fragments.append(len(sequence) - cut_sites[-1])  # dernier fragment

    return fragments
