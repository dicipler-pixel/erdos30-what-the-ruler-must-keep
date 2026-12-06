# Read-only source manifest

Repository: https://github.com/dicipler-pixel/periodic-primes-private

Pinned commit: `f502e9dff3f64cf5f62f22bd9db95431e963a296`.
Root: `research/erdos30-phase-paper-2026-12-03/`.
The following Git object identities were returned by the read-only connector at this commit. Original source bytes were not transferred into this local workbench; SHA-256 values in the right column are reported by the repository's manifest, not independently recomputed here. No remote write, push, publication, or paid run was performed.

| Path | Git blob | Reported SHA-256 |
|---|---|---|
| paper/singer_gaps_v2.pdf | 3a846305723b1b786fa1ad41002ba7e0175a1b20 | 8a3f4a6a85f3647d72b2399bbb1853c92aac8bb6ee99edefe89ab626f9a8cdfe |
| paper/singer_gaps_v2.tex | 2d10aab2c976b816c6704ba970a6dca5f79d7a8e | 277e6dfa8e6dac65e95f11006c14b584c86cd9e2a7667677f9952fdc7175aff8 |
| mixer/singer_gaps_mixer_v2.html | 29c670418c6e13842bd6d8187167d74333ed2b2b | 741dcc9d75008a68c447c7fab35625da2d5a5ffaa8a5fff0e6e369f02a2034f6 |

Read coverage: TeX main paper, mathematical sections and evidence/appendix excerpts reviewed through connector; not a completed line-by-line audit of all source. PDF fetched in base64; not rendered or visually inspected. Mixer HTML retrieved; actual nine-eye definitions, data sections and Eye 9 functions inspected; bundled library not reviewed. Original mixer not executed in a browser.

Additional read-only inputs (full or excerpts as noted):

| Path | Git blob when captured | Coverage |
|---|---|---|
| lp/occupancy_law.py | 666e8da1c8470612e32c1a32aecce0e522f393af | code |
| lp/exact_moment_lp.py | not retained | excerpt |
| lp/verify_certificates.py | not retained | excerpt |
| replay/Singer_Phase_Replay.js | ad0b33bdc9a24a444bb603b03bb5f7bb8cb7af82 | excerpt |
| replay/NOTES.md | 9c5ea3f4195ad0a52a4f6546bbb75ce22edbe9e6 | text |
| fable/bispec_row_check.py | 68fa672d5879f2b1d91a905f55298b349fd821a2 | excerpt |
| fable/window_compression.py | 7f0d47717ca2298ed6b5a05275b0e5aec23c9aed | excerpt |
| fable/coherent_metric.py | f2b3c856d43260327a2ec2138a7684790e3be8a5 | excerpt |
| paper/SWAP_CHECK.md | c7b90e7f343b7a9375e7f68b7932a8e8ee468ed5 | excerpt |
| paper/HASHES.txt | ca809114920500375aa4b1287eb5e41a2e483a85 | excerpt |
| breaker/BREAK_REPORT.md | bf0c88eae1f61edb58fe4f57ffee0edb4aa6857d | headings and excerpts |
| TALK_2026-12-03.md | 0c99da49439a7f310b53dc3eb971181f5b75f3a2 | text |
| fable/FABLE_REPORT.md | 7bc427f3d601af0801952f2aa619e3cf4ab8c457 | excerpt |
| mixer/README.md | 9d548f4564714fb788264393e98d4b95c87d10e7 | text |
| mixer/layercheck_v2.py | 986bba30c1716bb395830ed497c08c4b5bb0bc08 | code |
| mixer/singer_data_v1.js | 955d0c7b2b6cafed471599062351a210a58c3412 | excerpt |

`assignment.md` is the supplied request, copied byte-for-byte. All local scripts are independent implementations; the original scripts were not executed. The full raw coordinates are independently regenerated from the pinned polynomial conventions for q<=256 and the assignment's q=512 polynomial. Higher q uses independently selected primitive polynomials. The q1024/q2048 data are extensions, not source-reported tables. Each `q*_base.json` contains all base coordinates; each `q*_rows.csv` contains the orbit representative and observables; multiplication modulo v recovers all raw coordinates. Canonical translation frame is the unique directed distance-one pair; reflection is distinct unless explicitly merged.
