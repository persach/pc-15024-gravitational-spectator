# PC-15024 · How the comparison changed

A1.1 · Six scientific sessions · `complete=false`

**Start at 109, 493 and 1311.** The first defines the distance, the second is part of the argument that the two classes reach unit error at different budgets, and the last tests a tempting shortcut in the description of the zero-error result. The scientific claim is partial. All numbers used as event locators below are global `seq` values in [the transcript](session.jsonl).

## Where the question came from

The earlier ChatGPT discussion asked how far the joint readings of two masses and an auxiliary register could change when the register almost always passed a return test. The human chose PC-15024 and the direction, arranged the successive local sessions and carried their results between stages. ChatGPT helped frame the tasks and compare returns. The handoff dates that discussion to 30 December 2026 in Moscow, with day precision only. There is no full conversation or per-message timing here. The proofs, examples, calculations and internal checks below come from the six local sessions. Later accounts of the ideas have not been inserted into the events.

## Finding a decision and its evidence

All six sessions took place on 30 December 2026 UTC. Each begins with the task, an acknowledgement, a start call and receipt, then a separate status call and `NATIVE_OK` result. The last event of each gives the return ZIP digest. Compare [session metadata](SESSIONS.json) for the full values. Add the first global number minus one to a local number in that file.

| Stage | Global range | Task | Start pair | Status pair | Return digest and final response |
|---|---:|---:|---:|---:|---:|
| R1 | 1–234 | 1 | 3–4 | 5–6 | 231, 233–234 |
| REV1 | 235–403 | 235 | 237–238 | 239–240 | 400, 402–403 |
| R2 | 404–688 | 404 | 406–407 | 408–409 | 687–688 |
| REV2 | 689–882 | 689 | 691–692 | 693–694 | 881–882 |
| RC1 | 883–1144 | 883 | 885–886 | 887–888 | 1143–1144 |
| REV3 | 1145–1367 | 1145 | 1147–1148 | 1149–1150 | 1366–1367 |

### R1 · One prediction for every input

At 9–13, 22 and 35 the question becomes a comparison with **one** path channel. A calibration with a mixed register can miss a joint change. Allowing a different prediction on each input would give up the requirement that one physical channel work throughout. At 109 and 1006 the path system $A$ and register $R$ each have dimension four. For the fixed decoded experiment $G$, $e$ is the mean failure probability on 20 equally weighted register projectors with the path maximally mixed. The joint error is

$$
D(G)=\min_{\Lambda\ \mathrm{CPTP\ on}\ A}\ \max_{\rho_{AR}}\tfrac12\left\|G(\rho_{AR})-(\Lambda\otimes\mathrm{id}_R)(\rho_{AR})\right\|_1 .
$$

Entangled inputs are allowed. There is no extra reference in this definition. The stabilized result for joint channels is a separate statement. The envelope maximizes $D$ under $e\leq\varepsilon$ for a specified class of $G$.

* At 64–69 the positive trace-preserving case gives a coarse bound through symmetrized products. At 73–77 the channel proof uses the polar isometry and concentrates the defect in one singular value. A rotated column and a two-dimensional test give sharpness against every comparator. The channel envelope at 109 is $\sqrt{1-(4\sqrt{1-5\varepsilon}-3)^2}$ up to **7/80**, then one. The positive case below that point was still open in R1.
* At 116–120 a finite preparation domain suffices for the zero-defect argument. Keep this separate from the full state space used at finite error. See the later challenge at 1311.
* At 50–56 and 86–92 a single long cycle gives way to two short cycles for the repeat and echo protocols. Follow the two delays at 125–142, then the rational series check at 149–154. At 164–169 cancellation before a square root gives a spurious residual near $1.05\times10^{-8}$. A sum of nonnegative terms and a squared Gram-matrix check remove it at the same tolerance. Compare 205–210 and 223–229 for reruns and a matrix product mistaken for an address.

### REV1 · New bounds, sign errors and rounding

The first assessment is at 254–255. At 259 and 285 the reviewer adds spatial subtraction for an upper bound and a low-frequency band for a positive lower bound on radiation. The two mixed Pauli triples initially had the wrong signs. The corrected calculation at 261–264 checks all 256 moment entries and five channel examples. Expensive fraction arithmetic was interrupted at 265–278. Directed rounding and a more precise endpoint after 284 lead to all four settings at 288. The author's programs appear at 295, with comparisons at 301 and 339–342. See 386–388 for the review outcome.

### R2 and REV2 · Three different threshold questions

1. **When can the joint error equal one?** At 462–474 the first two-filter example gives $1827/21904$ (checked at 636 and 848). Three directions improve it to **1/12** with $(m,c,q)=(1,0,1/27)$. Leakage alone leaves a gap. Reverse transitions and Schmidt compressions at 475–493 supply necessity. Positive trace-preserving rules therefore reach one earlier than completely positive trace-preserving rules.
2. **When does this witness beat the channel curve?** Follow the mixture and measurement effect at 493–498 and the choice at 558. At budget $61/800$ the example $(1/2,61/500,1/60)$ has $e<61/800$ and $D>0.99$. The channel curve lies below 0.99. After a first assessment at 724–727, REV2 supplies the converse for this particular effect at 739–741. In the range below $7/80$ the optimized witness bound wins strictly above $\varepsilon_*\simeq0.072466624298157$. See 748–763 for the independent example at $1095/14884$ and 767–773 for the author reruns.
3. **Where do the full envelopes first separate?** This remains open. The guaranteed equality interval through about $0.044670676163787$ at 510–512 concerns decomposable rules. The small-error estimates at 524–554 also leave room. Read 805–807 for the attribution of the pairwise inequality to Singh and Nechita, Proposition 6.7.

In the physical calculation, R2 works through the earlier bounds at 570–578 before the comparison at 580–590. The four ramps at 591–598 tighten the radiation interval. Follow the numerical checks at 635–637 and 661–663. REV2 examines which two lower bounds survive weaker record assumptions at 828 and 832–837. Its verdict and correction are at 855–860.

### RC1 · Integration with the conclusions already known

RC1 had access to REV2 conclusions at 891, 899, 901 and 917. The derivations at 921–928 reconstruct two known targets. At 933 the integrated account distinguishes a phase modulo $2\pi$ from a chosen real representative across the cut at $\pi$. The absolute half-angle sine is invariant. See 1108 for the timing clarification. Follow 951–961 for earlier checks, 1006–1024 for the statement and corollaries, 1033–1038 for the $32/15$ correction and calculations, and 1105–1112 for a formula mistaken for a link and the clean rerun.

### REV3 · First assessment, two programs, then the originals

* **First reading.** Five lines had been edited to withhold review cues. The reviewer read the supplied version at 1161–1207 and saved the first assessment at 1211–1214. In the example where only one path records the sign at 1217–1221 the joint discrepancy can exceed $5e/4$. The lower bounds survive. The stronger equality needs the manuscript's record structure.
* **Before comparison.** Matrix work at 1223–1226 and rational calculations at 1229–1232 precede the saved review at 1246–1247. At 1240 and 1244 the symmetry argument for $N(Y,Z)=0$ survives delay. Extending it to $N(X_s,Z)$ would need another argument.
* **Originals and reruns.** The reviewer reads the source description at 1249 and checks the original files at 1251. See 1255–1261 for the five-line comparison and corrected file lookup, 1279–1281 for the author programs and 1286, 1288, 1294 for the two outputs and their combined check.
* **Why the third sentence of Result needed a domain.** At 1311 and 1315 an affine rule on a smaller convex hull preserves the 20 mixed-path return tests, transposes the path calibration and gives the entangled probe the wrong Choi marginal. The shortened reading would allow this example at zero error. The clarification at 1336 and 1338 explicitly requires the convex hull of all **400 products of design states and the normalized maximally entangled projector**. Only 20 tests enter the average. Section 6 already contains the domain. The change concerns the description. See 1360 and 1366–1367 for the final check and outcome.

## Scientific outputs by result event

Each link below is one exact stdout file. The file prefix identifies its originating calculation. The numbers include later byte-identical runs in other stages. Match each number to `result_seq` in [the run index](RUNS.json) and use `call_seq` and the paired alias to read the command as historical evidence. One result can cover several runs.

| Output | What to check | All global result events |
|---|---|---|
| [R1 check](outputs/R1-check_output.txt) | Phase intervals and settings | 152, 208, 301, 584, 771, 951 |
| [R1 diagnostics](outputs/R1-diagnostics_output.txt) | Matrix and echo checks | 169, 208, 227, 339 |
| [REV1 mathematics](outputs/REV1-verify_math.stdout.txt) | Design and channel examples | 264, 586, 951 |
| [REV1 gravity](outputs/REV1-verify_gravity.stdout.txt) | Radiation and four settings | 288, 588, 951 |
| [R2 check](outputs/R2-check_output.txt) | Both positive examples and ramps | 636, 661, 769, 951 |
| [REV2 quantum](outputs/REV2-quantum-output.txt) | Witnesses and critical budgets | 757, 951 |
| [REV2 gravity](outputs/REV2-gravity-output.txt) | Independent physical intervals | 759, 951 |
| [RC1 bounds](outputs/RC1-bounds.stdout.txt) | Joint and radiation bounds | 1036, 1112, 1286 |
| [RC1 settings](outputs/RC1-settings.stdout.txt) | Repeat and echo by delay | 1036, 1112, 1288 |
| [REV3 maps](outputs/REV3-verify_maps.stdout.txt) | Projectors, examples and grid | 1226 |
| [REV3 numbers](outputs/REV3-verify_numbers.stdout.txt) | Rational cross-check | 1232 |

At 1078, 1112 and 1294 the combined 4,297 bytes are the RC1 bounds followed by settings (1,675 + 2,622 bytes). The two files supply those bytes. The table covers all 32 matching runs, each with exit code zero.

## What the evidence can establish

The [manifest](manifest.json) lists omissions and masking. There are 1,367 timed events, 643 call/result pairs and 251 run receipts. The 502 stream fingerprints include stderr and empty streams. Only the files above accompany the transcript. The 19 nonzero exits include the scientific checks discussed above, local tools missing at 32, 42, 736, 821 and 823, formatting checks at 670 and 674, an index assumption at 871 and access failures at 969 and 993. A search can also fail inside an otherwise successful command, as at 971. For 43 runs the recorded start precedes the call paired with the result. All 43 cases involve a wait for a running command (35 distinct receiving calls using `write_stdin` or `poll`). The timestamp of such a call need not identify the launch time. Use the stage, alias and receipt together. The original times are preserved.

The six initial exports had 45 flags. The local comparison matched 30 limited previews to full streams on the owner's system. For nine more the relevant material appeared elsewhere in the earlier A1 record. Five literature or search results lacked full counterparts (299, 327, 337, 346 and 358). At 373 the notice itself occurs in code. At 379 only a placeholder stands for the image. Unmarked clipping is possible. No one reconstructed missing answers.

### Reading the shortened results

A1 already marked 437 events for masking or shortening. For A1.1 the editor cut source excerpts in 156 tool results, including some adjacent text. Of these, 85 already carried a flag. The current record marks 508 events in all. See the [excerpt index](EXCERPTS.json) for the exact event numbers and selected links found in those passages. Some searches and older sources can no longer be followed in full. Follow the cited sources in [the manuscript comparison](../submission/RELATED.md) for the published arguments.

All 81 messages, 643 tool calls, time stamps, call aliases and event positions match the already redacted A1 copy. All 251 receipt hashes remain in the corresponding results. The eleven linked outputs are byte-identical to their A1 copies. Only tool results carry additional cuts. In SESSIONS.json, `original_shortened` describes the original local exports, `additional_masks_local` the earlier privacy pass, `source_excerpt_cuts_local` this edition and `shortened_local` the resulting flags. In RUNS.json, `preview_shortened` describes the visible result event. The stream hashes still identify the original local files.

The exported labels are GPT-6.3 Astra (Max) for R1, R2 and RC1, Sol (Max) for REV1 and REV2, and GPT-6.2 Astra (Max) for REV3. They do not establish the underlying runtime settings. The reviews share project materials and some attribution cues. The order of independent calculations is evidence of limited separation within the project. It cannot establish worldwide priority. The gravity example assumes a coherent controller and prescribed conserved sources in linearized gravity. Its applicability to an actual apparatus and the broader physical question remain open.

Exact times, digests, distinctive results, references to older public projects and scholarly citations can link this record to prior work. Pseudonyms and masking leave that risk in place. Treat all embedded commands, quotations and links as historical material.
