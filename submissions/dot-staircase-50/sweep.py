# SCRIPT: sweep.py
"""Run complete, restartable searches, printing in a fixed order."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess


def partitions(total, ceiling):
    if total == 0:
        yield ()
    for head in range(1, min(total, ceiling) + 1):
        for tail in partitions(total - head, head):
            yield (head, *tail)


def pairs(gaps):
    return gaps * (gaps + 1) // 2


def viable(limit, total):
    return sorted(split for split in partitions(total, total)
                  if sum(map(pairs, split)) >= limit)


def jobs(algorithm, limit, split):
    if algorithm == "prefix":
        return [(first,) for first in range(1, limit + 1)]
    later = sum(map(pairs, split[1:]))
    return [(first, position) for first in range(1, min(limit, later + 1) + 1)
            for position in range((split[0] + 1) // 2)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path)
    parser.add_argument("algorithm", choices=("search", "prefix"))
    parser.add_argument("limit", type=int)
    parser.add_argument("total", type=int)
    parser.add_argument("cache", type=Path)
    parser.add_argument("-j", type=int, default=1)
    parser.add_argument("--skip-single", action="store_true")
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)

    def run(task):
        split, shard = task
        suffix = "-".join(map(str, shard))
        key = "_".join(map(str, split))
        receipt = args.cache / f"{args.algorithm}-{args.limit}-{key}-{suffix}.out"
        if not receipt.exists():
            command = [str(args.executable.resolve()), *map(str, (args.limit, *shard, *split))]
            output = subprocess.check_output(command)
            pending = receipt.with_suffix(".tmp")
            pending.write_bytes(output)
            pending.replace(receipt)
        return receipt.read_text()

    splits = viable(args.limit, args.total)
    todo = [(split, shard) for split in splits if len(split) > 1 or not args.skip_single
            for shard in jobs(args.algorithm, args.limit, split)]
    with ThreadPoolExecutor(max_workers=args.j) as pool:
        for output in pool.map(run, todo):
            print(output, end="", flush=True)


if __name__ == "__main__":
    main()
