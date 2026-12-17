"""Futoshiki Blitz solver.

Each cell keeps a bitmask of candidate values. A work queue propagates
three deductions to a fixed point: a solved cell removes its value from
its row and column peers, and an inequality a < b trims a below b's
largest candidate and b above a's smallest candidate. At the root,
when the queue drains, rows and columns are also scanned for hidden
singles (a value with one remaining home) and naked pairs (two cells
sharing the same two candidates, which then leave the rest of the
unit), repeated to a fixed point; below the root the cheaper queue
propagation alone carries the search, which branches on the unsolved
cell with the fewest candidates, ties broken by inequality degree.
"""

import os
import sys

_LAYOUTS = {}
_BELOW = [(1 << k) - 1 for k in range(9)]


def _layout(n):
    got = _LAYOUTS.get(n)
    if got is not None:
        return got
    peers = []
    for r in range(n):
        for c in range(n):
            ps = [r * n + cc for cc in range(n) if cc != c]
            ps += [rr * n + c for rr in range(n) if rr != r]
            peers.append(tuple(ps))
    units = [tuple(r * n + c for c in range(n)) for r in range(n)]
    units += [tuple(r * n + c for r in range(n)) for c in range(n)]
    got = (peers, units)
    _LAYOUTS[n] = got
    return got


def _solve(n, givens, ineq):
    peers, units = _layout(n)
    m_cells = n * n
    full = (1 << n) - 1
    smaller = [[] for _ in range(m_cells)]
    greater = [[] for _ in range(m_cells)]
    degree = [0] * m_cells
    for a, b in ineq:
        greater[a].append(b)
        smaller[b].append(a)
        degree[a] += 1
        degree[b] += 1
    order = sorted(range(m_cells), key=lambda i: -degree[i])
    below = _BELOW

    def propagate(masks, fired, queue):
        inq = bytearray(m_cells)
        stack = []
        for i in queue:
            if not inq[i]:
                inq[i] = 1
                stack.append(i)
        while stack:
            i = stack.pop()
            inq[i] = 0
            m = masks[i]
            if m == 0:
                return False
            if m & (m - 1) == 0 and not fired[i]:
                fired[i] = 1
                for p in peers[i]:
                    pm = masks[p]
                    if pm & m:
                        nm = pm ^ m
                        if nm == 0:
                            return False
                        masks[p] = nm
                        if not inq[p]:
                            inq[p] = 1
                            stack.append(p)
            sm = smaller[i]
            if sm:
                limit = below[m.bit_length() - 1]
                for a in sm:
                    am = masks[a]
                    nm = am & limit
                    if nm != am:
                        if nm == 0:
                            return False
                        masks[a] = nm
                        if not inq[a]:
                            inq[a] = 1
                            stack.append(a)
            gt = greater[i]
            if gt:
                keep = ~below[(m & -m).bit_length()]
                for b in gt:
                    bm = masks[b]
                    nm = bm & keep
                    if nm != bm:
                        if nm == 0:
                            return False
                        masks[b] = nm
                        if not inq[b]:
                            inq[b] = 1
                            stack.append(b)
        return True

    def unit_scan(masks):
        """Hidden singles + naked pairs. Returns queue, [] or None."""
        queue = []
        marked = bytearray(m_cells)
        for unit in units:
            counts = [0] * n
            last = [0] * n
            pairs = {}
            for i in unit:
                m = masks[i]
                mm = m
                while mm:
                    b = mm & -mm
                    v = b.bit_length() - 1
                    counts[v] += 1
                    last[v] = i
                    mm ^= b
                if m & (m - 1) and m.bit_count() == 2:
                    pairs[m] = pairs.get(m, 0) + 1
            for v in range(n):
                c = counts[v]
                if c == 0:
                    return None
                if c == 1:
                    i = last[v]
                    bit = 1 << v
                    if masks[i] != bit:
                        if not masks[i] & bit:
                            return None
                        masks[i] = bit
                        if not marked[i]:
                            marked[i] = 1
                            queue.append(i)
            for pm, c in pairs.items():
                if c > 2:
                    return None
                if c == 2:
                    for i in unit:
                        m = masks[i]
                        if m != pm and m & pm:
                            nm = m & ~pm
                            if nm == 0:
                                return None
                            masks[i] = nm
                            if not marked[i]:
                                marked[i] = 1
                                queue.append(i)
        return queue

    def search(masks, fired, queue, depth=0):
        while True:
            if not propagate(masks, fired, queue):
                return None
            pick = -1
            pick_size = 99
            for i in order:
                size = masks[i].bit_count()
                if 1 < size < pick_size:
                    pick = i
                    pick_size = size
                    if size == 2:
                        break
            if pick < 0:
                return masks
            queue = unit_scan(masks) if depth == 0 else []
            if queue is None:
                return None
            if not queue:
                break
        m = masks[pick]
        while m:
            bit = m & -m
            m ^= bit
            child = masks[:]
            child[pick] = bit
            got = search(child, bytearray(fired), [pick], depth + 1)
            if got is not None:
                return got
        return None

    masks = [full] * m_cells
    queue = []
    for i, g in enumerate(givens):
        if g:
            masks[i] = 1 << (g - 1)
            queue.append(i)
    solved = search(masks, bytearray(m_cells), queue)
    return [mask.bit_length() for mask in solved]


def solve_batch(data):
    nums = iter(map(int, data.split()))
    t = next(nums, 0)
    out = []
    for _ in range(t):
        n = next(nums)
        k = next(nums)
        givens = [next(nums) for _ in range(n * n)]
        ineq = []
        for _ in range(k):
            r1 = next(nums); c1 = next(nums); r2 = next(nums); c2 = next(nums)
            ineq.append((r1 * n + c1, r2 * n + c2))
        grid = _solve(n, givens, ineq)
        for r in range(n):
            out.append(" ".join(map(str, grid[r * n:(r + 1) * n])))
    return "\n".join(out) + ("\n" if out else "")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    try:
        for entry in sorted(os.listdir(in_dir)):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is None:
        data = sys.stdin.buffer.read()
        if data.strip():
            sys.stdout.write(solve_batch(data))
        return
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    result = solve_batch(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()
