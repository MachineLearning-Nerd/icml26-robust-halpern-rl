# Evidence

## Production path

~~~text
repro/src/robust_halpern.py
        |
        v
repro/src/verify_halpern.py
        |
        v
outputs/verdict.json
        |
        v
repro/src/finalize_gate.py
        |
        +--> outputs/gate.json
        +--> publication_gate.json
~~~

## Result

- Finite or algebraic diagnostics: 6/6 pass
- Paper claims independently verified: 0/6
- Overall status: INCONCLUSIVE

The finite values are: C1 slope `-0.445`; C2 discounted/RHI ratio `2500`;
C3 gap `0.2542` versus span `1.1483`; C4 span `1.4179` to `0.000679`; C5
variance median `0.0758`, maximum `0.0840`; and C6 exact-model gap `0.0000`.
These values are diagnostic evidence only. In particular, C5 does not run the
paper's recursive or thresholded estimator and C6 does not use sampled data.
