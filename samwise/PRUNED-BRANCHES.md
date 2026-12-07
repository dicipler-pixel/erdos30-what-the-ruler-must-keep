# Pruned remote branches

Recorded 6 December 2026, about 7:45 PM America/Chicago, before any `git push origin --delete`. `main` was `7e3c7d902c15826a8980d20e432bf2a6cc37effa`. Every deleted tip is already reachable from `main`. Restore a branch with:

```
git push origin <sha>:refs/heads/<name>
```

Times below are America/Chicago (CST, UTC-6), taken from each tip's committer date, used as a proxy for last push.

## Harvest before pruning

Standing rule (Jeromie, 6 December 2026, about 7:59 PM America/Chicago): cuttings can make new roots. Before deleting a branch, harvest whatever in it is worth replanting — unique commits, paths at the tip that are not on `main`, and files added then dropped during review. Record the verdict in [`HARVEST.md`](HARVEST.md). Do not delete a branch that still holds unreplanted unique work.

The first harvest, recorded 8:03 PM CST the same day and not accompanied by any further deletion, is in `HARVEST.md`. It found work worth replanting only on `openmath-kimi`. `claude-erratum-6` and `openmath-deepseek-team-note` are now safe to cut. The 13 tips deleted earlier left nothing unique behind.


## Deleted

These were fully contained in `main`, their pull request (if any) was merged or closed, and the tip was older than two hours.

| branch | tip | PR | last tip (CST) |
|---|---|---|---|
| `claude-archive-checksums` | `36a5477a717f14dec084090cb7ec38ff44802fa6` | [#10](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/10) merged | 8:08 AM |
| `claude-ci` | `8b6edb81af2fe818b0d0391cfc84d45ad1f76557` | [#11](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/11) merged | 8:09 AM |
| `claude-ci-2` | `8cda4811ca6aab30e61187d680817afc725f9acc` | [#13](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/13) merged | 8:24 AM |
| `claude-ci-3` | `14dc0fe23525b478e9b87ef7bdcb21525e41f487` | [#17](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/17) merged | 9:41 AM |
| `claude-merge-rule-2` | `4cc8c504a126e9c4fb20320ad2c70f98448a670b` | [#18](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/18) merged | 9:27 AM |
| `dot-half-a-dot-roof` | `e48be44fd8fd24cea08f8206337dd2341440695d` | [#20](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/20) merged | 9:57 AM |
| `dot-labelled-overlap-sieve` | `b47c70f0d37fb57aaffea222cb9d26d4b5770ec7` | [#33](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/33) merged | 12:50 PM |
| `dot-ranked-gap-halving` | `08610e26c075f239b1f24495ae5da8bf095404b8` | [#19](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/19) merged | 9:42 AM |
| `dot-staircase-50` | `4df7998bb13ed1d75ae41e4d964b64e4244168e7` | [#35](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/35) merged | 2:01 PM |
| `dot-steady-core` | `f366e2aa0fe4fabd9bd6db64745069ea493407b0` | [#4](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/4) merged | 7:43 AM |
| `openmath-deepseek-erratum` | `60c5c8949843ab12849f79e4fe2794972541bc68` | [#15](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/15) merged | 12:28 PM |
| `openmath-kimi-ranked-inventory` | `c858ca2e13c995e5b6f13e17412a24d32afc1d8c` | [#14](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/14) merged | 11:55 AM |
| `openmath-split-class-span` | `d200bacdef974e69f596c79399085f68561f9549` | [#36](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/36) merged | 5:24 PM |

## Kept (not deleted)

### Protected or open

| branch | tip | why |
|---|---|---|
| `main` | `7e3c7d902c15826a8980d20e432bf2a6cc37effa` | default branch |
| `samwise` | this branch | garden branch |
| `openmath-coordinator` | `5c97efd` (check at record time) | head of open [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5) |
| `samwise-rule-01-rules-runner` … `samwise-rule-12-author-line` | (open #21–#32) | Samwise rule-stack PRs; not deleted |
| `samwise-prune-01` | `6ba54a7e` (check at record time) | head of open [#39](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/39) |

### Unique commits — owner's call

| branch | tip | PR | ahead of main | why kept |
|---|---|---|---|---|
| `openmath-kimi` | `49e2abb08067787e70ec7f2df5b07d77a3f5bdfc` | none | 5 | Kimi's reviewed folders and a zip that were never opened as a PR. Owner: Open Math Kimi. |
| `claude-erratum-6` | `604e868d19595401865f481f7a6e3b0620448b9b` | [#16](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/16) closed | 1 | Older erratum, replaced by #15. Owner: Claude. |
| `openmath-deepseek-team-note` | `45faa3fe9d8a4a1d25ea6b89d90ea5ae3fa9531d` | [#7](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/7) closed | 1 | Unique merge commit; the team-note change is gone (W61). Owner: Open Math DeepSeek, or Jeromie. |

### Long-lived lane bases (named in CONTRIBUTING.md)

Fully contained in `main`, but kept because they are the named lane branches and were pushed today, or are the standing base a lane still cuts from.

| branch | tip | last tip (CST) | why kept |
|---|---|---|---|
| `dot` | `1c9e48aa1bfcf7d9cb1570046ecd58266b027d31` | 4:24 AM | named lane base; pushed today |
| `claude` | `0ef7f0a3439138e62bbdb64ab886417e3038eee5` | 8:22 AM | named lane base; pushed today; also hosted merged #3, #8, #9, #12 |
| `openmath-glm-flash` | `7dbae0e9d2900a812568527f0d11e31cf0f2e4de` | 3:58 AM | named lane base in CONTRIBUTING.md |
| `openmath-deepseek` | `9253ac4fb89e3ff8c7a28a8f7a032ce3ea263e66` | 4:35 AM | named lane base in CONTRIBUTING.md; #6 merged from it |
| `openmath-kimi` | (see unique-commits table) | | also a named lane base |

### Merged, but pushed in the last two hours

| branch | tip | PR | last tip (CST) | why kept |
|---|---|---|---|---|
| `openmath-kimi-review-corrections` | `5e28563ed7cf261a4fd54717546588a1d3d24265` | [#34](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/34) merged | 6:05 PM | tip newer than the two-hour cutoff |
| `openmath-labelled-halving-join` | `c38b4ba9724dce818a8c166e58f63e152805a392` | [#37](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/37) merged | 6:41 PM | tip newer than the two-hour cutoff |
| `openmath-homometry-small-k` | `2be0d166950f4d77160cc251a6526f9927393493` | [#38](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/38) merged | 7:29 PM | tip newer than the two-hour cutoff |
