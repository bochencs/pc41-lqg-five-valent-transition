# PC-41 verification log

2026-12-14

1. Read the problem, V2 specification, checker, record and negative fixtures. The admissible valences are 4 and 5; the local record is 4.
2. Computed the two singlets and twelve leg/branch/ordering blocks using polynomial spin coordinates. Six blocks vanish under the squared grasp. Two more cancel at eigenvalue 140/16. Seven distinct positive spectral terms remain.
3. Checked the staged certificate with the unmodified V2 entry point. Result: valid, level A, L3, objective and score 5, record improvement.
4. Ran the independent standard-library reconstruction under Python 3.13.13 with `-B`, `-BO` and `-BOO`. All three gave the same seven-term verification and strict negative interval.
5. Ran the original `check.py` with the absolute submission directory as its argument using `python3 -B`. Captured stdout with `tee` into `trace/checker_verdict.json` and `check_output.txt`; `cmp` confirmed byte equality. Certificate size: 575 bytes.

Thread limits: `OMP_NUM_THREADS=4`, `OPENBLAS_NUM_THREADS=4`, `LEAN_NUM_THREADS=3`. The independent reconstruction is single-process and requires no external packages.
