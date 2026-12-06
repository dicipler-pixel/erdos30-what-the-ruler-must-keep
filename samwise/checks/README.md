# samwise/checks: cheap enforceable checks (6 December 2026)

Nothing here modifies an existing file. Each script carries its name inside the file.
Run from the repository root unless noted.

| Check | What it enforces | Command | Time |
|---|---|---|---|
| `check_branch_layout.py` | The mechanical part of `CONTRIBUTING.md`: no overwrite of existing files, one `submissions/<name>-<topic>/` folder, `SCRIPT:` header, README grade and "Not checked", a receipt file, `SHA256SUMS` match, no binaries. | `python3 samwise/checks/check_branch_layout.py origin/main origin/<branch>` | under 1 s |
| `check_dot_q512_table.py` | Independently recounts the q = 512 table in `submissions/dot-addressed-window-witness/README.md` (largest gap 3,612 and 416 empty starts for unit 515; 13 marks in the 1229 window). Run it on the `dot` branch, or after PR #2 merges. | `python3 samwise/checks/check_dot_q512_table.py` | about 2 s |
| `indep_rs/` | Rust port of `independent.cpp` from the `claude` submission, parallel over the first gap. Reproduces the archive control visit counts and the branch's no-cover visit counts exactly, so it can replay the L = 48 single run of 11 in about 15 minutes on 6 threads instead of about 1.5 hours on one core. | `cd samwise/checks/indep_rs && cargo build --release && ./target/release/indep_rs 48 11 48 6` | about 15 min |

## Expected output of `indep_rs` (visited counts are the exact C++ numbers)

```
./indep_rs 22 7 22 4    -> exists:false visited 4904469      (archive control)
./indep_rs 22 6 21 4    -> exists:false visited 41519        (archive control)
./indep_rs 19 6 19 4    -> exists:false visited 111195       (archive control)
./indep_rs 29 8 29 4    -> exists:false visited 89350575
./indep_rs 38 9 38 4    -> exists:false visited 1037153431
./indep_rs 46 10 46 4   -> exists:false visited 24747501980
./indep_rs 48 10 47 4   -> exists:false visited 20560145354
./indep_rs 48 9 45 4    -> exists:false visited 28133480
```

For "cover exists" cases the program stops at the first hit in each thread, so its visited count is partial
(`visited_partial`) and only the gap vector is meaningful.

## Proposed CI (not added, `.github/` is outside this branch's scope)

```yaml
# .github/workflows/layout.yml
on: pull_request
jobs:
  layout:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with: { fetch-depth: 0 }
      - run: python3 samwise/checks/check_branch_layout.py origin/${{ github.base_ref }} HEAD
      - run: sha256sum -c SHA256SUMS
```
