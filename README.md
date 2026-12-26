# diff-match-patch for Blood

Port of google/diff-match-patch (commit 62f2e68, Apache-2.0, see LICENSE) to
anomalyco/blood 0.0.23. Text is a sequence of Unicode code points (`[u32]`);
use `dmp.chars(str)` and `dmp.text_of(cs)` to convert. `blood test` runs the tests.

Files: diff.blood, match.blood, patch.blood, codec.blood, dmp_tests.blood.

## Behavior notes
- `split_max`, `last_index_of` and `x_index` follow Java/JS/C++, not the Python port.
- Character classes in semantic cleanup are Unicode-aware (JS treats only ASCII as alphanumeric).
- `match_main` fails with `PatternTooLong` above 64 code points.

## Benchmark
Median ms per operation, lower is better. Diff_Timeout = 0, 2-core Xeon 2.10 GHz
shared VM, 3 shuffled rounds, at least 2 s warm-up per run, 7 samples per round
(3 for Python and LuaJIT).

| workload | Blood | C++ | Java | C# | JS | LuaJIT | Python |
|---|---|---|---|---|---|---|---|
| diff_lines_s (~12 KB) | 74.8 | 118 | 107 | 85.5 | 363 | 1400 | 4560 |
| diff_chars_s | 190 | 196 | 320 | 274 | 713 | 1790 | 12400 |
| diff_lines_l (~175 KB) | 8.64 | 13.3 | 9.63 | 11.8 | 26.2 | 604 | 297 |
| patch_make | 79.2 | 88.3 | 115 | 78.8 | 273 | 1120 | 3870 |
| apply_exact | 0.658 | 0.417 | 0.633 | 1.03 | 0.495 | 0.785 | 0.443 |
| apply_fuzzy | 1.43 | 2.11 | 2.09 | 2.39 | 2.96 | 6.87 | 19.7 |
| match (200 queries) | 5.75 | 8.11 | 8.07 | 9.74 | 18.2 | 45.7 | 109 |
| codec | 2.11 | 6.94 | 3.01 | 6.93 | 4.03 | 9.30 | 11.5 |
| geometric mean vs Blood | 1.00x | 1.37x | 1.35x | 1.55x | 2.55x | 8.77x | 16.8x |

### Reading the numbers
- Noisy machine: the typical p10-p90 spread per implementation was 20-50% of the
  median. Treat gaps under about 1.3x as ties.
- Blood times exclude the one-off `str` to `[u32]` conversion of the inputs.
- Blood release builds keep overflow checks; C++ (-O3 -march=x86-64-v3) has none.
- C++ needed `toAscii` -> `toLatin1` to build on Qt 5. No other upstream edits.
- C# emits lowercase %xx escapes; its diffs match apart from that.
- LuaJIT works on bytes, not characters, and needs a small `bit32` shim.
- Patch workloads are not identical work: each port builds its own patches
  (118 to 149 for the small pair). All of them turn s1 into exactly s2.
- Not run: Dart (old Dart 1 code), Objective-C (needs Apple frameworks), Python 2.

## Correctness
- Selected upstream JavaScript test vectors, ported: 11 test blocks pass.
- Random differential testing (3,000 cases per seed) against Java, Python and JS.
- With identical patches as input, across 24,000 cases there was no case where
  Blood's patch_apply differed from both Java and JS. Java threw on a few inputs.
  This comparison caught one bug in the port (`x_index`), now fixed.

## Reproducing
The scripts in bench/ use absolute paths: the upstream clone at /home/claude/dmp
and this bench folder at /home/claude/bench; edit them for another layout. Copy the
four library .blood files into bench/blood and bench/fzblood, run gen.py, build
each driver (C++ also needs the patched upstream copy in bench/cpp), then
`python3 run.py check`, `python3 run.py bench`, `python3 report.py`.
