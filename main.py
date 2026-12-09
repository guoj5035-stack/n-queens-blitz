import os
import sys


def count_solutions(n):
    full = (1 << n) - 1

    def dfs(cols, diag_down, diag_up):
        if cols == full:
            return 1
        avail = full & ~(cols | diag_down | diag_up)
        total = 0
        while avail:
            bit = avail & -avail
            avail ^= bit
            total += dfs(cols | bit, (diag_down | bit) << 1, (diag_up | bit) >> 1)
        return total

    total = 0
    half = n // 2
    for col in range(half):
        bit = 1 << col
        total += 2 * dfs(bit, bit << 1, bit >> 1)
    if n & 1:
        bit = 1 << half
        if bit == full:
            return total + 1
        cols = bit
        diag_down = bit << 1
        diag_up = bit >> 1
        avail = full & ~(cols | diag_down | diag_up)
        sub = 0
        for col in range(half):
            b = 1 << col
            if avail & b:
                sub += 2 * dfs(cols | b, (diag_down | b) << 1, (diag_up | b) >> 1)
        total += sub
    return total


def solve(data):
    cache = {}
    out = []
    for tok in data.split():
        n = int(tok)
        if n not in cache:
            cache[n] = str(count_solutions(n))
        out.append(cache[n])
    return "\n".join(out) + ("\n" if out else "")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if len(sys.argv) > 2:
        in_dir, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
            f.write(solve(data))


if __name__ == "__main__":
    main()
