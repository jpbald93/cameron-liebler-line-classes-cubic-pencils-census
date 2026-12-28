**Verdict: minor revision** — the census results are supported by the logs and I found no error in the mathematics, but Theorem 1.2 contains a clause that contradicts Table 1, and several verification claims in §3 are not backed by the code or logs supplied.

Everything below was checked by reading the paper, sources and logs; I ran nothing.

**F1 (major) — Theorem 1.2, sentence after the bullets.** "In Table 1 the bracketed counts of normal forms by type are totals over a class and its complement in Ω; for a shift orbit that contains the complement of each of its members ($q=5,9,17$) they are the plain counts of the class" is false for the printed table. Table 1 gives plain counts per directly attained orbit (e.g. $q=23$: `240 (22) [T1: 66]; 288 (22) [T2: 22]`), as the caption, §2 ("Table 1 gives the plain counts") and `SUPPLEMENT_ERRATA.md` all say. The sentence is a leftover from r1, where the brackets were pair totals. Fix: delete it, or replace it by "plain counts per directly attained orbit; pair totals are in `census_summary.txt`".

**F2 (minor) — §3.1, §3.4; `LAYER13_BLIND.md`, `LAYER14.md`, `LAYER15_CLAIMS.md`.** "Every numbered statement has a check record" and "`LAYER14.md` audits every numbered statement" refer to audits of r1 (layers 13, 14) and r2 (layer 15), not the final text.
- `LAYER13_BLIND.md` and `LAYER14.md` rows 5–6 certify the stale "brackets = totals over the pair" wording of F1 as "identical".
- `LAYER14.md` says the geometry check "covers q ≤ 17 only" and predates the $H$ example of Remark 1.6.
- `LAYER15_CLAIMS.md` quotes a §4 sentence that is no longer in the paper (it lists "Lemmas 2.1 and 2.2 as stated" and "the cubic-pencil content of Theorem 1.3" as claimed NONE-FOUND rows).
- §3.1 says "the edits answering round 3 are recorded", while the header pins the text at r3. If edits followed round 3, the final text is not the reviewed r3.

Fix: re-run layers 13–15 on the final text, or state in §3.1/§3.4 which revision each layer audited. Say whether the pinned text is pre- or post-round-3 edits.

**F3 (minor) — Theorem 1.3 and Table 1 caption ($q=17$ split); `check_numbers.py`.** The split "64 normal forms with $D=2q$ … 32 … with $D=q$" (caption: "16 with $D=2q$ and 32 with $D=q$") is cited in `REPRO.md` §4 and `LAYER14.md` to the checks `q17_E_split` and `q17_first_kind_8`. Those checks sit inside `if q in (23, 27, …, 59):` and never execute; `check_numbers.log` prints no check line for $q=17$. The supplied logs give only `Dq=12 T1=48 T2=48`. Fix: move the $q=17$ block out of that branch, re-run, and print the per-type per-$D$ counts.

**F4 (minor) — §2, §3.3, §3.5 ("fingerprints … discharged").** Three gaps between the claim and the code:
- **Wrong vector at $q=32$.** §3.3 says pass 2 of `indep_exact32.c` compares "the vectors of $2520-W$". The code uses `Wc[u]=q*q - W[u]` with `W = hi - q*R`; the complement weight is $D-W$. Pass 2 therefore groups a rescaled $R_f$, not the complement vector. The same line is in `indep_cls.c`, where it is unused.
- **`cls.c` fingerprints never read at $q=32$.** `HASH_COLLISIONS 0` refers to the independent program's own FNV hash, tested only between lexicographically adjacent classes. The h1 conclusion still holds, because five exact classes match five `cls.c` classes.
- **No cross-check of h2 against h1.** `indep_exact.py` keeps separate dictionaries for h1 and h2. Every "complement = the other direct orbit" statement rests on a `cls.c` h2 fingerprint equalling another class's h1. This affects the T1/T2 pairs, the two 420/840/1404 orbits, and the $q=32$ pairings 495↔528. No exact check covers that equality; `indep_shiftcheck.py` tests complements only at $q=5,9,17$.

Fix: use $D-W$, and compare the canonical vector of the complement exactly with the canonical vectors of the direct classes for all thirteen $q$. Otherwise state that complement pairing rests on 64-bit fingerprints.

**F5 (minor) — Lemma 2.1 statement.** "after an invertible affine substitution and multiplication by a scalar" is weaker than what the census needs. Theorems 1.2 and 1.3 need "affine substitution alone", since scalar multiples are "not divided out". The stronger statement appears only in the text after the lemma (the $e^3=c$ argument). Fix: state the lemma without the scalar and move the absorption argument into the proof.

**F6 (minor) — Remark 1.6.** "The map $(s,r)\mapsto(r/s+s,s^2)$ is a bijection from $s\ne0$ onto $\{s\ne0\}$" is wrong: the image is the set where the second coordinate ($O$'s variable $r$) is non-zero. The next clause uses an undefined $y$ ("the locus $y=0$ of $O$"). The identity and its consequences $R_H=R_O+1-q\mathbf 1_{u=0}$, $N_U(H)=N_U(O)+q$ are correct. Fix: write "onto $\{(x,y):y\ne0\}$" and "the locus $r=0$ of $O$".

**F7 (minor) — Table 1 caption.**
- "or (at $q=5,9$) a shift of the orbit itself" omits $q=17$. Both 144 orbits there are self-complementary up to shift (Remark 1.5, `indep_shiftcheck.log`).
- The parenthesis "when $x=(q^2-1)/2$ both have the same parameter" invites reading the two 144 entries at $q=17$ as a complementary pair; they are not.
- "the parameters in parentheses are the numbers of shifts" should read "the numbers in parentheses".

**F8 (minor) — §2 Checks, last sentence; `STATEMENT_SHEET.md`.** "Checks (1)–(3) were re-done … by an independent program" overstates Check (2). `check_numbers.py` contains no [B26e] data: it compares against a hard-coded copy of the paper's own Table 1, and only the multiset of (parameter, shifts) plus totals. The by-type brackets are printed, not asserted (they do agree with the log by eye). Fix: say Check (2) is a manual comparison with [B26e, Table 2], or add that table to the script; assert the by-type counts.

**F9 (minor) — §2/§3.3 "literal shifts".** "The independent check confirms that at $q=8,9,27,32$ the census classes are literal shifts of the known classes" is tested on one representative per fingerprint class. Other members are shift-and-Frobenius images, so the conclusion still rests on the cited Frobenius invariance from [B26f]. Fix: add a direct test that the shift-canonical form of $W$ equals that of $W\circ\mathrm{Frob}$ for each class, or weaken the sentence.

**F10 (minor) — §3.5 and the records, geometry scope.**
- "checked by the all-lines geometry at $q\le17$" conflicts with $q=23$ in §3.3 and the first sentence of §3.5. `STATEMENT_SHEET.md`, `LAYER14.md` and `VERIFICATION.md` layer 10 also say $q\le17$.
- `indep_geom_23_27.log` ends in `KeyError: '27'`. The $q=23$ results precede the crash, but the log name suggests a $q=27$ run that did not happen.
- `VERIFICATION.md` §3 prints "q = 17: 52 220 points"; the correct figure is 5 220.
- "(and by the identity of the two classes of lists in the census)" is unintelligible; rephrase.

**F11 (informational) — §3.3, what `indep_geom.py` tests.** Two of the listed checks are tautologies in the code. "Lines of sum $qD$ are exactly $\{N=v_1\}$" holds identically, since the line sum is $q(v_2-N_\ell)$. "Invariant under a norm-1 generator" holds because the weight depends only on $\mathrm N v$. The substantive checks are that all line sums lie in $\{0,qD\}$, the count $x(q^2+q+1)$, and sum 0 through $P$. Also, the extra $q=17$ representative is a second first-kind polynomial, not one of the 32 forms of (E) with $D=q$. Say so.

**F12 (informational) — §3.3 "shares with `cls.c` the field labelling".** This is not true at $q=9$. `indep_cls.c` takes the first irreducible modulus ($x^2+1$, not primitive), while `cls.c` takes the first primitive one ($x^2+x+2$). `VERIFICATION.md` and `REPRO.md` §4 ("first primitive polynomial") contradict the source header ("irreducibility by Frobenius test"). This is harmless and slightly strengthens independence; correct the record.

**F13 (minor) — Abstract and notation.**
- $P$ and $\pi$ are used in the abstract without definition.
- §2 typesets the file name as mathematics twice ("$cls.c$").
- "$h_1$", "$h_2$" and "h1 class" in §3.3 are never defined in the paper.
- In Conjecture 1.4, "27 is the only characteristic-3 field" needs "with $q\ge23$", since 9 is in the census.
- (E): "the twist … gives the complementary class" holds only up to a shift at $q=5,9,17$.

**F14 (minor) — Acknowledgements.** The canonical AI paragraph says the assistant wrote "the Lean proofs and the Python checking scripts" and that "every formalised statement is checked by the Lean kernel", then retracts both for this paper. It omits the C programs `cls.c` and `indep_cls.c`, which §3.3 says the assistant wrote. Adapt the paragraph to this paper.

**F15 (informational) — References.** [AD09]: the pages should be verified; I believe they are 235–273, not 255–290. [GL21] and [AG25] lack volume and pages. `GATE.md` and `SCOUT.md` say "25 files" where §3.2 correctly says 25 entries (22 files).

**Checked, no issue:**
- **(A) Proposition 1.1.** I re-derived the weight, the sums on $\Omega$, through $P$ and in $\pi$, $c(P)=-S$, the total $(q^2+q)S$, the parameter formula (spot values $q=5$: 12, $q=23$: 240), the complement, the one-valued case and $AA^{\mathrm T}=(q^2+q)I+J$.
- **(A) Known examples and theorems.** The values and parameters of (E), (F), (E$_2$) match the logs; $s^3-sr^2$ is one-valued with $N=q(q-2)$. The $q$-lists are right (thirteen fields; next 71, 81, 83, 89). The bullets of Theorem 1.2, $n=13$ at $q=27$, and the $q=5,8,9,11$ sentences and eight first-kind polynomials of Theorem 1.3 (with $n=s^2+3r^2$ the first irreducible at $q=17$) agree with the data. Conjecture 1.4 is stated as a conjecture at class level. Remark 1.5 agrees with the data and with [B26e] as quoted; first kind is excluded at 29, 41, 53 by shift count (4 against $q-1$).
- **(A) Lemmas.** Lemma 2.1: transitivity and the complement dimensions hold in every characteristic and match the totals $4q^4+q^5$, $4q^4+q^6$, $3q^4+2q^5$; the existence of $X^3+aX^2+b$ is correct. Lemma 2.2 is correct.
- **(B)** `cls.c` matches §2: field, $f_2$ complement, $U$ list (covering list; 48/468 against 32/260), early stop, handling of $d$, 2520 flag, canonical form, period, `MAXQ`. Table 1 matches `census_summary.txt` (halved where `cluster.py` doubles) and the thirteen `indep_q*.log`.
- **(C)** The 56 lines of `run_census.sh` recount correctly; the $q=32$ composite file is described accurately; timings match; §3.6 is honest.
- **(D)** Statement numbers are unique and all internal references resolve. The gate's old labels are disclosed. `REVIEW_TRIAGE.md` was not among the materials, so I could not check it.
- **(E)** §4 matches the gate (2 EXISTS-FULL cited, 6 EXISTS-PARTIAL, 8 NONE-FOUND). Counts and coverage limits match `SCOUT.md`. The first-kind wording is careful.
- **(F)** The abstract is about 275 words with no citations. Every reference is cited and vice versa. Spelling is British; there are no host names or version tokens.
- **(G)** Remark 1.6, the $q=32$ bullet and Table 1 agree: 30752 + 984064 are pair totals, 15376 + 492032 per class. `indep_pencils.log` supports ordinary = T4/T5 and supersingular = T1; the T2 complement pairing is subject to F4.
- **(H)** §5 states the limits plainly.