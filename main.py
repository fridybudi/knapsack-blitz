# knapsack-blitz: exact 0/1 knapsack, method picked per case from its bounds.
import os
import sys


def solve_case(items, capacity):
    usable = [(w, v) for w, v in items if w <= capacity and v > 0]
    if not usable or capacity == 0:
        return 0
    total_weight = sum(w for w, _ in usable)
    if total_weight <= capacity:
        return sum(v for _, v in usable)
    n = len(usable)
    total_value = sum(v for _, v in usable)
    if n <= 30:
        return meet_in_middle(usable, capacity)
    if n * capacity <= 2_000_000:
        return dp_by_weight(usable, capacity)
    if n * total_value <= 2_000_000:
        return dp_by_value(usable, capacity, total_value)
    # Fallback: whichever DP dimension is smaller.
    if capacity <= total_value:
        return dp_by_weight(usable, capacity)
    return dp_by_value(usable, capacity, total_value)


def dp_by_weight(items, capacity):
    dp = [0] * (capacity + 1)
    for w, v in items:
        for cap in range(capacity, w - 1, -1):
            cand = dp[cap - w] + v
            if cand > dp[cap]:
                dp[cap] = cand
    return dp[capacity]


def dp_by_value(items, capacity, total_value):
    inf = capacity + 1
    dp = [inf] * (total_value + 1)
    dp[0] = 0
    reached = 0
    for w, v in items:
        reached += v
        for val in range(reached, v - 1, -1):
            cand = dp[val - v] + w
            if cand < dp[val]:
                dp[val] = cand
    best = 0
    for val in range(total_value + 1):
        if dp[val] <= capacity:
            best = val
    return best


def meet_in_middle(items, capacity):
    half = len(items) // 2
    left, right = items[:half], items[half:]

    def subsets(part):
        out = [(0, 0)]
        for w, v in part:
            out += [(sw + w, sv + v) for sw, sv in out if sw + w <= capacity]
        return out

    right_subs = subsets(right)
    right_subs.sort()
    pruned = []
    best_v = -1
    for w, v in right_subs:
        if v > best_v:
            pruned.append((w, v))
            best_v = v
    import bisect

    weights = [w for w, _ in pruned]
    best = 0
    for w, v in subsets(left):
        idx = bisect.bisect_right(weights, capacity - w) - 1
        if idx >= 0:
            cand = v + pruned[idx][1]
            if cand > best:
                best = cand
    return best


def main():
    input_dir = "/input"
    data = None
    test_id = None
    if os.path.isdir(input_dir):
        names = sorted(os.listdir(input_dir))
        if names:
            test_id = names[0][:-3] if names[0].endswith(".in") else names[0]
            with open(os.path.join(input_dir, names[0]), "rb") as fh:
                data = fh.read()
    if data is None:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    pos = 0
    cases = nums[pos]
    pos += 1
    answers = []
    for _ in range(cases):
        n, capacity = nums[pos], nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        answers.append(str(solve_case(items, capacity)))
    out_dir = "/output"
    if test_id is not None:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, test_id + ".out"), "w") as fh:
            fh.write("\n".join(answers) + "\n")
    else:
        sys.stdout.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
