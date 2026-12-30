# Work log for PC-15024

All entries refer to 30 December 2026 UTC. Times are approximate unless copied from a recorded run. The earlier intervals are reconstructed from the authors' development notes, handoffs, dated idea records, two internal AI reviews and their preserved calculation outputs. The final interval draws on the integrating session's own records. This selective, anonymized account omits private conversations and raw execution records. It cannot provide a full agent trajectory or establish coverage of missing events.

The human chose the problem, directed the work and arranged the two checks. ChatGPT framed the question of one channel valid for every joint input and later asked whether the channel and positive bounds coincide. Codex author sessions developed the mathematics, apparatus and programs. Separate Sol review sessions contributed new arguments. The integrating Codex session reconstructed them with the proposed conclusions already known.

## 10:46–11:05 and follow-up checks

- The starting point was Qian's [calibration result](https://github.com/OpenRSI-Foundation/physics-commons/issues/7123). Averaging the reference preserved that quantity but could erase the coherent joint error. The analysis switched to an estimate of the Jordan multiplication defect for positive rules. The Pauli average still left fifteen blocks, which needed a separate order bound.
- For joint channels, completing a contraction gave a loose estimate. Its polar isometry and concentration of the singular-value deficit gave the sharp curve. Changing a single output column and testing against the entire reference face furnished the matching lower bound. The finite preparation calculation used a second moment of reconstruction weights bounded by 376.
- The initial mirrored source design needed a second, reversed stroke. Full containment in a plateau made both retarded directions calculable. Time reflection supplied the separate noise cancellation. The calculations used monotone panels and then integrated polynomial powers with a geometric tail. The resulting angle was approximately $0.0606506675293034162$ radians.
- The rational certificate used `python3 -I -B check.py`. In an auxiliary floating-point diagnostic, subtraction of nearly equal quantities before a square root gave a spurious ideal-echo error near $1.05\cdot10^{-8}$. Nonnegative terms and a Gram-matrix check of the square removed it. A preliminary bibliographic identifier, 0707.4208, was unrelated and dropped.

## 11:27–11:52

The first review derived a full-spectrum upper bound from spatial subtraction and a positive lower bound from a narrow frequency band. An initial Pauli enumeration used a wrong plus sign on two mixed triples. The corrected products are $-ZX$ and $-XZ$. All 256 second-moment entries then agreed.

The first independent gravity calculation was stopped during costly trigonometric rational arithmetic. Outward rounding of the angle to 30 decimal places made that step tractable. A second attempt exposed a rounding issue in the explanation of the echo table. Using the sharper single-device value before multiplying by the mass factor restored the last digits. The corrected mathematical and gravity checks finished at about 11:31 and 11:36. Their spectral limits were $2.96\cdot10^{-44}$ from below and $8.017\cdot10^{-18}$ from above.

## 12:33–12:55

- The conjectured equality of the two envelopes failed. A first filter with one reversed pair reached unit error at $1827/21904$ (its active score was $(2+35/37)^2+24/37$). Sharing the reversed transition over three levels lowered this to $1/12$. Leakage probabilities alone did not control coherent inputs. The necessity proof used a marked level and compression in the Schmidt subspace.
- Mixing a direct column with the reversed contribution and differentiating the score gave strict separation below the plateau. The argument for equality on an initial interval used a decomposition with **global** transposition. It could not be applied to every positive map. The limiting argument instead used three input columns at once, leaving a loss at rank four.
- A preliminary spectral-band approach was superseded by a whole-spectrum argument. A quadratic test function bounded the derivative norm on each ramp. Endpoint strips had to be counted when differencing second derivatives. The first complete calculation around 12:48 and a clean replay around 12:55 enclosed the sign exponent between $1.603\cdot10^{-21}$ and $6.510\cdot10^{-20}$.

## 13:17–13:50

A second review recorded its first assessment before opening the programs. Around 13:19 it derived the converse for the three-parameter witness. Its separate checks, `python3 -I -B verify_quantum.py` and `python3 -I -B verify_gravity.py`, were run around 13:24. Both author programs were replayed around 13:25. The reviewer found the prior pairwise result in Singh and Nechita around 13:27–13:29. Around 13:37 the reviewer identified weaker record assumptions for the two physical lower bounds. A missing numerical dependency had interrupted an auxiliary prior-work diagnostic. A temporary environment allowed that comparison to finish. The two programs supplied here need no such dependency.

## Integration from 14:11

The two additions were reconstructed separately. For the converse, strictness survives the split at $m=d$ and excludes equality of the derivative at the root. For the physical extension, the within-branch product bounds the sign overlap even with joint residual records. The two conclusions appear as Corollaries 1 and 2. They have not received external review in this form.

At 14:14 all six preserved scientific programs were run separately with `python3 -I -B`. The two author outputs had 2575 and 1498 bytes. The two review pairs had 271 and 2403 bytes, then 4240 and 1484 bytes. Every complete output matched its reference byte for byte and all six error streams were empty.

The public searches included `find.py --show PC-15024`, `find.py --cites PC-15024 -n 10` and `find.py 'spectator complete positivity' --kind result -n 4`. An all-state issue search found only PCR-7123 for this problem. A standalone thread lookup failed. Journal links that failed through search opened by direct public retrieval. The journal PDF fixed the location of Proposition 6.7 and the primary article conventions were compared with the proof. Seven source texts matched the cited revisions. See [Related work](submission/RELATED.md).

The integrated calculation added explicit checks on mixed Pauli products, four score moments, interval endpoints and the printed table. An editing substitution also touched the angular factor $32/15$ and was corrected before the run. The description of the long-path response now distinguishes a circular phase measurement from a real response interval crossing $\pi$. Local equation rendering caught no further TeX errors after repair of a display delimiter.

At 14:23 the integrated programs ran under CPython 3.14.10 in the following order.

```sh
python3 -I -B submission/bounds.py
python3 -I -B submission/settings.py
```

The first program enclosed the witness endpoint between 0.0724666242981571679 and 0.0724666242981571680. The second checked all four rows of the return table. The [complete output](check_output.txt) has 4297 bytes. These calculations are author checks of substitutions and examples. The universal estimates depend on the analytic arguments.
