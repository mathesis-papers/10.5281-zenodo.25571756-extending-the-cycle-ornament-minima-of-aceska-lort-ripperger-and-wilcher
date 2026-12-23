"""Finite tests of the square construction and the gap and triangle inequalities."""
from collections import defaultdict

def check(s, p, n):
    pairs = defaultdict(list)
    centers = []
    start = n + 1
    r, t = s // 2, (s + 1) // 2
    for length in (2*r+1, 2*t-1, 2*t, 2*r):
        block = range(start, start + length)
        for i in range(length // 2):
            a, b = block[i], block[-i-1]
            pairs[b-a].append((a, b))
        if length % 2:
            centers.append(block[length // 2])
        start += length
    a, b = centers
    pairs[b-a].append((a, b))
    squares = []
    for k in range(1, s+1):
        (a, c), (b, d) = pairs[k]
        squares.append((a, b, c, d))
    for x in range(start, n + 4*p + 1, 4):
        squares.append((x, x+2, x+1, x+3))
    assert len(squares) == p
    assert sorted(x for row in squares for x in row) == list(range(n+1, n+4*p+1))
    balance = defaultdict(int)
    for row in squares:
        for j, x in enumerate(row):
            w = row[j-1] - row[(j+1) % 4]
            assert 1 <= abs(w) <= n
            balance[abs(w)] += x if w > 0 else -x
    assert balance == {k: 0 for k in range(1, s+1)}
    labels = range(n+1, n+3*s+1)
    deficit = sum(labels) - 2*sum(labels[-s:])
    assert 2*deficit == s*(2*n-s+1) > 0


def pairings(labels):
    """All perfect matchings, counted once by the partner of the minimum."""
    if not labels:
        yield ()
        return
    a = labels[0]
    for i, b in enumerate(labels[1:], 1):
        for rest in pairings(labels[1:i] + labels[i+1:]):
            yield ((a, b),) + rest


def check_supports(s):
    from collections import Counter
    valid, maximum = 0, 0
    for pairs in pairings(tuple(range(1, 4*s+1))):
        gaps = Counter(b-a for a, b in pairs)
        if len(gaps) != s or set(gaps.values()) != {2}:
            continue
        valid += 1
        maximum = max(maximum, sum(gaps))
        ordered = sorted(gaps, reverse=True)
        for r in range(1, s+1):
            assert sum(ordered[:r]) <= 2*r*(2*s-r)
        assert (sum(gaps) == 2*s*s) == all(a <= 2*s < b for a, b in pairs)
        for k in gaps:
            (a, c), (b, d) = [pair for pair in pairs if pair[1]-pair[0] == k]
            row = (a, b, c, d)
            weights = [row[i-1] - row[(i+1) % 4] for i in range(4)]
            assert set(weights) == {-k, k}
            assert sum(x*w for x, w in zip(row, weights)) == 0
    assert maximum == 2*s*s
    print('Order', s, 'has', valid, 'pairings with each of s gaps twice.')


def check_direct():
    """All cyclic label orders on two indistinguishable directed squares."""
    from itertools import permutations
    feasible = set()
    n = 8
    labels = set(range(n+1, n+9))
    for triple in permutations(labels - {n+1}, 3):
        first = (n+1,) + triple
        rest = labels - set(first)
        for order in permutations(rest - {min(rest)}):
            balance = defaultdict(int)
            for row in (first, (min(rest),) + order):
                for i, x in enumerate(row):
                    w = row[i-1] - row[(i+1) % 4]
                    balance[abs(w)] += x if w > 0 else -x
            if not any(balance.values()):
                assert len(balance) <= 2
                if len(balance) == 2:
                    feasible.add(tuple(sorted(balance)))
    predicted = set()
    for pairs in pairings(tuple(sorted(labels))):
        gaps = sorted(b-a for a, b in pairs)
        if gaps[0] == gaps[1] < gaps[2] == gaps[3]:
            predicted.add((gaps[0], gaps[2]))
    assert predicted == feasible
    print('Two-node sets for two squares at n = 8:', sorted(feasible))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for s in range(1, 257):
        for n in (s, s+1, 3*s+7):
            for p in (s, s+1, 2*s+3):
                check(s, p, n)
        pairs = [(2*i-j, 4*s-2*i+2-j) for j in (0, 1) for i in range(1, s+1)]
        assert sorted(x for pair in pairs for x in pair) == list(range(1, 4*s+1))
        gaps = sorted((b-a for a, b in pairs), reverse=True)
        assert gaps == sorted(list(range(2, 4*s, 4))*2, reverse=True)
        for r in range(1, s+1):
            assert sum(gaps[:2*r]) == 4*r*(2*s-r)
    print('Square labelings and triangle inequalities verified for 2304 parameter triples.')
    print('Sharp examples verified for orders 1 through 256.')
    for s in (1, 2, 3):
        check_supports(s)
    check_direct()
