# PC-41 · Five-valent Euclidean loop insertion

The exact coefficient of $\mathrm iN_vV_\star/(3\ell_0^2)$ for the prescribed `five` transition lies strictly between **−1.825148265736307** and **−1.825148265736306**. Its seven spectral terms are in `submission/transition.json`.

The local V2 checker returned **level A, L3, score 5**, improving its registered valence of 4. Five is the largest supported source valence and L3 is the highest milestone implemented. This result concerns one Euclidean matrix element, not the full Lorentzian constraint or its physical state space.

## Reproduction

Run from the package root with Python 3.9 or later:

```sh
python3 -B verify.py
python3 -BO verify.py
python3 -BOO verify.py
shasum -a 256 -c SHA256SUMS
```

`verify.py` uses only the standard library. It reconstructs the canonical file from the spins and tangents, compares its bytes, and proves the stated interval by integer roots. `Proof.md` derives the polynomial representation and lists the block moments.

For the separate official check, set `VERIFIER` to the task's `tests/verifier` directory and use a Python environment with SymPy:

```sh
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 LEAN_NUM_THREADS=3
python3 -B "$VERIFIER/check.py" "$PWD/submission"
```

`check_output.txt` and `trace/checker_verdict.json` contain identical copies of the official output. Only `transition.json` belongs in the submission directory.
