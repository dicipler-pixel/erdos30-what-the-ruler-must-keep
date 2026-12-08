# q=8192 mapping certificate checked by the one-dial replay

Write `N=2^39-1=8191v`, `v=67117057`. The primitive-polynomial objects are
represented by bit coefficients. The old polynomial `f_o=0x8000000011` is
`X^39+X^4+1`; the baseline `f=0x8000000093` is
`X^39+X^7+X^4+X+1`. `g` is the residue of `X` in the baseline field.

The supplied residue `t=46322905 modulo v` is **not** a complete field
exponent. In particular, `g^t` is not the supplied root. That reduced residue
alone would not justify importing a unit.

The replay checks, before evaluating any dial:

1. `beta=0x22416fddcc` obeys `beta^39+beta^4+1=0` in the baseline field.
2. Both generators and `beta` pass exact order tests at the prime divisors
   `7,79,8191,121369` of `N`.
3. The independently recovered complete logarithm **L=448388263665** satisfies
   `g^L=beta`. A baby-step/giant-step recovery of L used approximately
   `sqrt(N)` entries; replay verifies the asserted logarithm by direct exact
   exponentiation, without relying on that search or on an experimental
   equality of units.
4. `L mod v=t`. Define `r=t^(-1) mod v=38152295`. The replay checks
   `t*r=1 mod v` and `1664655*r mod v=20925234`.

Let `φ` be the field isomorphism taking the old generator to `beta`. Since
`beta=g^L`, for every old address `i`,

```
φ(g_old^i)=g^(L*i).
```

Trace is preserved by a field isomorphism, and changing an address by a
multiple of `v` multiplies a field element by an `F_q^*` scalar. Therefore
`t*D_old=D_new`, not `t^(-1)*D_old=D_new`. Equivalently
`D_old=t^(-1)*D_new`. This is why the **inverse** residue is used:

```
1664655*D_old = (1664655*r) mod v * D_new
             = 20925234*D_new.
```

The executable then constructs the two complete dials directly, sorts them,
reports zero mismatches at all 8193 positions, and obtains 184060 at
44668203 → 44852263. It separately computes the unchanged-unit baseline value
68512. These later comparisons are evidence of the dial equality; they are not
allowed to substitute for checking the root, full logarithm and inverse.
