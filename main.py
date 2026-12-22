import os

# '#' -> '0' (blocked/visited), anything else -> '1' (free): board -> big-int mask
T01 = bytes(48 if i == 35 else 49 for i in range(256))
# '1' -> '.', '0' -> '#': big-int mask string -> board bytes
TB = bytes(46 if i == 49 else 35 for i in range(256))
K = 8    # frontier size above which we switch to the bitboard
P = 32   # bitboard levels between "frontier small again?" checks


def solve(C, rows):
    # flat board, 2-cell wall border on every side
    W = C + 4
    pad = b'#' * (2 * W + 2)
    g = bytearray(pad + b'####'.join(rows) + pad)
    s = g.find(b'S')
    e = g.find(b'E')
    a, b, c, d = 2 * W + 1, 2 * W - 1, W + 2, W - 2
    # E walled in -> unreachable
    for q in (e + a, e - a, e + b, e - b, e + c, e - c, e + d, e - d):
        if g[q] != 35:
            break
    else:
        return -1
    g[s] = 35
    front = [s]
    dist = 0
    n = len(g)
    n1 = n - 1
    Eb = 1 << (n1 - e)
    W2 = 2 * W
    while True:
        # small frontier: plain level-by-level BFS on the bytearray
        while len(front) <= K:
            dist += 1
            nf = []
            ap = nf.append
            for p in front:
                for q in (p + a, p - a, p + b, p - b, p + c, p - c, p + d, p - d):
                    if g[q] != 35:
                        g[q] = 35
                        ap(q)
            if g[e] == 35:
                return dist
            if not nf:
                return -1
            front = nf
        # large frontier: whole-frontier big-int bitboard (bit = n-1-index)
        Fm = int(g.translate(T01), 2)
        z = bytearray(b'0') * n
        for p in front:
            z[p] = 49
        f = int(z, 2)
        k = 0
        while True:
            dist += 1
            x1 = (f << 1) | (f >> 1)
            x2 = (f << 2) | (f >> 2)
            f = ((x1 << W2) | (x1 >> W2) | (x2 << W) | (x2 >> W)) & Fm
            if f & Eb:
                return dist
            if not f:
                return -1
            Fm ^= f
            k += 1
            if k == P:
                k = 0
                if bin(f).count('1') <= K // 2:
                    break
        # frontier shrank (corridor): back to list BFS
        front = []
        while f:
            t = f.bit_length() - 1
            front.append(n1 - t)
            f ^= 1 << t
        g = bytearray(format(Fm, '0%db' % n).encode().translate(TB))


def main():
    try:
        ind = '/input'
        names = os.listdir(ind)
        outd = '/output'
    except OSError:
        ind = 'C:/input'
        names = os.listdir(ind)
        outd = 'C:/output'
    name = [x for x in names if x.endswith('.in')][0]
    with open(ind + '/' + name, 'rb') as fh:
        tok = fh.read().split()
    T = int(tok[0])
    i = 1
    out = []
    for _ in range(T):
        R = int(tok[i])
        i += 2
        out.append(str(solve(int(tok[i - 1]), tok[i:i + R])))
        i += R
    try:
        os.mkdir(outd)
    except OSError:
        pass
    with open(outd + '/' + name[:-3] + '.out', 'w', newline='\n') as fh:
        fh.write('\n'.join(out) + '\n')


main()
