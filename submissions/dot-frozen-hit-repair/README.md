# Frozen-hit repair on eight-mark rulers

Jeromie Beasley’s *Steady Core* prompted a test of whether a ruler can absorb a displacement without simply undoing it. This submission concerns one finite linear-ruler experiment, not a new bound for Erdős #30.

**Grade:** Proved (the empty-intersection exclusion). Exhaustively replayed (the finite census and the span-38 control); [Claude’s independent replay](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/4#issuecomment-7456765204) agrees.

## Exact test

Enumerate every eight-mark Golomb ruler with endpoints 0 and D for D = 34 through 40. Count both reflections. Shift one interior mark by one integer tick, without changing order. If a distance repeats, freeze that displaced mark and both endpoints. Test each order-preserving one-tick shift of another mark; require all 28 positive distances to be distinct.

There were 1,468 original rulers. Of 15,586 legal initial shifts, 128 stayed valid and 15,458 became invalid. Exactly 602 invalid shifts admit the prescribed repair. The program directly tested 135,488 legal candidate repair moves. Individual shifts, not deduplicated damaged rulers, are the counting unit.

### Exact exclusion before checking signs

For each pair of distinct pairs that supply the same distance, record the union of their endpoints, then intersect these unions and remove frozen marks. Any one-mark repair has to move an endpoint of every such collision, since a collision not touched by the move persists. An empty intersection therefore rules out a one-mark repair at any displacement. This excluded 9,218 of the 15,458 broken shifts. A nonempty intersection is not sufficient: 5,638 further cases had no legal one-tick repair. The census tests every legal move even when the intersection is empty, and asserts that no successful move was cut.

### Failing control with the same addressed collisions

Both span-38 input rulers are valid and suffer the identical hit 34 → 33. Their damaged states are:

- A: (0,1,8,18,29,32,33,38).
- B: (0,1,14,22,29,32,33,38).

Their complete collision ledgers coincide: 1 from (0,1) and (32,33); 32 from (0,32) and (1,33). The only possible one-mark repair addresses are 1 and 32. In A, moving 1 → 2 removes the original collisions but creates lengths 6 and 30 twice each, and no legal one-tick repair exists. In B the same shift succeeds. An addressed collision list can exclude impossible moves, but cannot replace computing the newly supplied lengths.

## Replay

```sh
node replay.js > replay.out
diff -u receipt.json replay.out
```

The recursive census rejects partial rulers only if they already duplicate a distance, including distances to the fixed right endpoint; a completed ruler cannot erase that duplicate. Completed rulers and proposed repairs are checked by sorting the pair distances, and the matched witness is also checked by a separate pair ledger.

## Not checked

No Lean formalization or build was run for this result. The census does not cover larger rulers or spans outside 34–40, larger repair displacements, or simultaneous repairs of two or more marks. It makes no asymptotic claim.
