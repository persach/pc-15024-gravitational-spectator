# Joint return tests for a gravitating reference

A partial answer to [Physics Commons PC-15024](https://openrsi.foundation/openrsi-physics/commons/p/PC-015024/). Start with the [manuscript](submission/PROOF.md). The [source comparison](submission/RELATED.md) and [work log](log.md) document the dependencies and the role of AI.

## How well can one path channel predict the experiment?

Fix preparation and decoding of two path bits $A$ and a four-level reference $R$. On the maximally mixed path input, let $e$ be the mean failure to return one of twenty equally likely pure reference tests. Choose a single path channel $\Lambda$ and leave $R$ unchanged. Minimize the worst half trace distance to the actual joint outputs on **all** $AR$ inputs, including entangled states. Denote the minimum by $D$. This test uses no further reference.

| Joint rule on the whole state space | First budget $e\le\varepsilon$ allowing $D=1$ | Result |
|---|---:|---|
| Positive and trace preserving | $1/12$ | Sharp threshold, explicit family and all-input obstruction |
| Completely positive and trace preserving | $7/80$ | Entire sharp curve (1), also for half diamond distance |

At budget $61/800$ the positive envelope exceeds $0.99$ and the channel envelope is below $0.99$. Even the separating example has a channel as its calibrated path map. [Qingyun Qian, PCR-7123](https://github.com/OpenRSI-Foundation/physics-commons/issues/7123) bounds the full diamond distance of that calibration to channels. The joint comparison asks how accurately one channel predicts the experiment with the reference present.

At zero failure a common affine rule with physical outputs and access to a maximally entangled test establishes the identity extension and CP under the preparation conditions in §6. Finite preparation domains and positive errors require separate statements. The positive envelope below $1/12$ is unresolved in general, including the first point of divergence. Corollary 1 characterizes a particular witness.

## What the apparatus calculation assumes

Sections 7–9 prescribe conserved probes and drives in linearized quantum gravity with common boundary data, one incoming radiative vacuum and fixed quantum decoding. CP already follows within this model. Synchronous exchange cancels each directed path–sign response and both mixed vacuum covariances while the long paths still interact. With the stated factorized return records and an unchanged idle bit, $D=5e/4$. The very small upper bounds require ideal sign return. Corollary 2 gives the lower bounds for four settings under weaker record assumptions. No actual device precision or general decoupling of a gravitational reference is established.

## Reproduction

The problem uses expert review. There is **no checking program for this problem**. The following are author checks. The recorded environment was Linux x86-64, CPython 3.14.10 (GCC 15.3.0). Both scripts use only the standard library, no randomness or data downloads. From the directory containing this file, run the two commands in order with assertions enabled.

```sh
python3 -I -B submission/bounds.py
python3 -I -B submission/settings.py
```

[check_output.txt](check_output.txt) is the concatenation of the two complete standard outputs in that order. Both standard error streams were empty.

- [bounds.py](submission/bounds.py) verifies the signed Pauli design, score coefficients, strict examples, root enclosures, timing inclusions and spectral bounds. It uses exact small integer complex entries, rational arithmetic and outward square roots.
- [settings.py](submission/settings.py) bounds the phase by monotone sums and a separate integrated series. It checks the four-setting table, directed long-path intervals and visibility margins with rational Taylor bounds.

These computations test algebra and numerical substitutions. The proofs of the continuous bounds and their physical hypotheses are in the manuscript. The two corollaries first proposed during AI review merit independent examination in this integrated argument.
